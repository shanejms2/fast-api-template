from datetime import datetime, timedelta, timezone
from typing import Annotated, Union
import time
import logging

from fastapi import Depends, FastAPI, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from jose import JWTError, jwt
import bcrypt
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Process time middleware
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    """Add X-Process-Time header to track request processing time"""
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all incoming requests with method, path, and status code"""
    start_time = time.perf_counter()
    
    # Log request
    logger.info(f"Request: {request.method} {request.url.path}")
    
    response = await call_next(request)
    
    # Calculate process time
    process_time = time.perf_counter() - start_time
    
    # Log response
    logger.info(f"Response: {response.status_code} - {request.method} {request.url.path} - {process_time:.4f}s")
    
    return response

# Security headers middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    """Add security headers to all responses"""
    response = await call_next(request)
    
    # Add security headers
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    
    return response

# Security configuration
# In production, use a strong secret key and store it in environment variables
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Fake user database - in production, this would be a real database
# Note: Passwords are now properly hashed with bcrypt
fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "$2b$12$MIPNL5gPJNoBHJGgRIBtNew1qPpZnDQKAfpWBDaPyd4CXsgOVppme",
        "disabled": False,
    },
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderson",
        "email": "alice@example.com",
        "hashed_password": "$2b$12$gzFVfYiWuH3EviOqSqPVg.xX4bKtAHrjS21.ziTlmaY1QwWCNs90q",
        "disabled": True,
    },
}

# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# Pydantic models for data validation
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Union[str, None] = None


class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


# Password hashing and verification functions using bcrypt directly
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash using bcrypt.
    
    Args:
        plain_password: Plain text password to verify
        hashed_password: Hashed password to check against
        
    Returns:
        True if password matches, False otherwise
    """
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )


def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt.
    
    Args:
        password: Plain text password
        
    Returns:
        Hashed password string
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


# User management functions
def get_user(db: dict, username: str) -> UserInDB | None:
    """
    Get user from database by username.
    
    Args:
        db: User database
        username: Username to look up
        
    Returns:
        UserInDB object if found, None otherwise
    """
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)
    return None


def authenticate_user(db: dict, username: str, password: str) -> UserInDB | bool:
    """
    Authenticate a user with username and password.
    
    Args:
        db: User database
        username: Username to authenticate
        password: Plain text password
        
    Returns:
        UserInDB object if authentication successful, False otherwise
    """
    user = get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


# JWT token functions
def create_access_token(data: dict, expires_delta: Union[timedelta, None] = None) -> str:
    """
    Create a JWT access token.
    
    Args:
        data: Data to encode in the token
        expires_delta: Optional expiration time delta
        
    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> UserInDB:
    """
    Get current user from JWT token.
    
    Args:
        token: JWT token from Authorization header
        
    Returns:
        UserInDB object if token is valid
        
    Raises:
        HTTPException: If token is invalid or user not found
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode and verify JWT token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    
    # Get user from database
    user = get_user(fake_users_db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(
    current_user: Annotated[UserInDB, Depends(get_current_user)]
) -> UserInDB:
    """
    Get current active user (not disabled).
    
    Args:
        current_user: Current user from token
        
    Returns:
        UserInDB object if user is active
        
    Raises:
        HTTPException: If user is disabled
    """
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


# API Endpoints
@app.post("/token", response_model=Token)
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Token:
    """
    OAuth2 password flow endpoint with JWT tokens.
    
    Accepts username and password as form data and returns a JWT access token.
    This endpoint is compatible with OAuth2 specifications.
    """
    # Authenticate user
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token with expiration
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")


@app.get("/users/me", response_model=User)
async def read_users_me(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
) -> User:
    """
    Get current user information.
    
    This endpoint requires authentication and returns the current user's data.
    """
    return current_user


@app.get("/users/me/items")
async def read_own_items(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
):
    """
    Get items owned by the current user.
    
    This endpoint requires authentication and returns user-specific items.
    """
    return [
        {"item_id": "Foo", "owner": current_user.username},
        {"item_id": "Bar", "owner": current_user.username},
    ]


@app.get("/items/")
async def read_items(
    current_user: Annotated[UserInDB, Depends(get_current_active_user)]
):
    """
    Example protected endpoint that requires authentication.
    
    Returns items with user information.
    """
    return {
        "items": [
            {"item_id": 1, "name": "Item 1"},
            {"item_id": 2, "name": "Item 2"},
        ],
        "user": current_user.username
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint that doesn't require authentication.
    """
    return {"status": "healthy", "message": "API is running"}


# Utility endpoint to create new users (for testing/demo purposes)
@app.post("/users/create")
async def create_user(username: str, password: str, email: str = None, full_name: str = None):
    """
    Create a new user with properly hashed password.
    
    This is a utility endpoint for testing. In production, you'd want
    proper user registration with email verification, etc.
    """
    if username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Hash the password
    hashed_password = get_password_hash(password)
    
    # Create user
    user_data = {
        "username": username,
        "email": email,
        "full_name": full_name,
        "hashed_password": hashed_password,
        "disabled": False,
    }
    
    fake_users_db[username] = user_data
    
    return {
        "message": "User created successfully",
        "username": username,
        "email": email
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)