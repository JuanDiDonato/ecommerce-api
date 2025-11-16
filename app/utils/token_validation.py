import os
from typing import Optional, Any

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import SecurityScopes, HTTPAuthorizationCredentials, HTTPBearer


class UnauthorizedException(HTTPException):
    def __init__(self, detail: str, **kwargs):
        super().__init__(status.HTTP_403_FORBIDDEN, detail=detail)

class UnauthenticatedException(HTTPException):
    def __init__(self):
        super().__init__(status.HTTP_401_UNAUTHORIZED, detail="Requires authentication")


class VerifyToken:
        """Does all the token verification using PyJWT"""

        def __init__(self):
            # This gets the JWKS from a given URL and does processing so you can
            # use any of the keys available
            jwks_url = f'https://{os.environ.get("AUTH0_DOMAIN")}/.well-known/jwks.json'
            self.jwks_client: jwt.PyJWKClient = jwt.PyJWKClient(jwks_url)


        async def verify(self, security_scopes: SecurityScopes, token: Optional[HTTPAuthorizationCredentials] = Depends(HTTPBearer())):
            if token is None:
                raise UnauthenticatedException()

            # This gets the 'kid' from the passed token
            try:
                signing_key: Any = self.jwks_client.get_signing_key_from_jwt(token.credentials).key
            except jwt.exceptions.PyJWKClientError as error:
                raise UnauthorizedException(str(error))
            except jwt.exceptions.DecodeError as error:
                raise UnauthorizedException(str(error))

            try:
                payload = jwt.decode(
                    token.credentials,
                    signing_key,
                    algorithms=os.environ.get("AUTH0_ALGORITHMS"),
                    audience=os.environ.get("AUTH0_API_AUDIENCE"),
                    issuer=os.environ.get("AUTH0_ISSUER")
                )
            except Exception as error:
                raise UnauthorizedException(str(error))

            return payload
