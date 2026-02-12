# api/models.py

from pydantic import BaseModel


class User(BaseModel):
    """User model for API responses."""
    
    user_id: int
    username: str
    email: str
    is_active: bool


class Dataset(BaseModel):
    """Dataset model for API responses."""
    
    dataset_id: int
    name: str
    description: str
    user_id: int


class Visualization(BaseModel):
    """Visualization model for API responses."""
    
    visualization_id: int
    title: str
    type: str
    dataset_id: int


class Prediction(BaseModel):
    """Prediction model for API responses."""
    
    prediction_id: int
    value: float
    timestamp: str
    dataset_id: int


class Report(BaseModel):
    """Report model for API responses."""
    
    report_id: int
    title: str
    content: str
    user_id: int