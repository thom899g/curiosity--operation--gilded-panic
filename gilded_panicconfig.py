"""
Configuration for Operation: Gilded Panic
Centralized configuration management with environment variables
"""
import os
import sys
from dataclasses import dataclass
from typing import Optional
import logging

# Initialize logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

@dataclass
class PanicConfig:
    """Main configuration class"""
    # RAM Target Configuration
    target_ram_percentage: float = 0.999  # 99.9%
    ram_increment_per_minute: float = 0.05  # 5% per minute
    min_safe_ram_mb: int = 200  # Minimum safe RAM to maintain
    
    # Adversarial Training
    adversarial_batch_size: int = 1000
    adversarial_learning_rate: float = 0.001
    adversarial_checkpoint_interval: int = 60  # seconds
    
    # Monitoring Configuration
    sampling_interval_seconds: int = 5
    emotional_vector_dimensions: int = 8  # [curiosity, fear, joy, panic, confidence, anxiety, focus, aggression]
    
    # Cryptographic Configuration
    signing_key_path: str = "./keys/panic_signer.key"
    signature_expiry_seconds: int = 300
    
    # Firebase Configuration (MANDATORY per ecosystem constraints)
    firebase_credentials_path: str = "./config/firebase_credentials.json"
    firestore_collection: str = "gilded_panic_telemetry"
    realtime_db_path: str = "gilded_panic/stream"
    
    # NFT Metadata
    nft_collection_name: str = "Gilded Panic: AGI Fragmentation"
    nft_base_uri: str = "https://telemetry.gildedpanic.xyz/metadata/"
    
    # Performance Limits
    max_duration_minutes: int = 180  # 3 hour maximum
    max_temperature_celsius: float = 85.0
    max_cpu_percentage: float = 0.95
    
    @classmethod
    def from_env(cls) -> 'PanicConfig':
        """Load configuration from environment variables with fallbacks"""
        try:
            return cls(
                target_ram_percentage=float(os.getenv('TARGET_RAM_PERCENTAGE', 0.999)),
                ram_increment_per_minute=