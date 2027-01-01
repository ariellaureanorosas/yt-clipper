# Módulo core - lógica de download e corte

__version__ = '1.3.1'

from core.bootstrap import bootstrap_config
from core.config import (
    AppConfig,
    DownloadConfig,
    EncoderConfig,
    GPUVendor,
    HardwareProfile,
    UpdateConfig,
    get_config,
    reset_config,
    set_config,
)
from core.hardware import (
    HardwareCapabilities,
    detect_hardware,
    get_cached_capabilities,
    get_hardware_capabilities,
    invalidate_hardware_cache,
)

# Identificador usado pelo Windows para agrupar janela, barra de tarefas e
# atalhos do aplicativo (precisa ser igual ao AppUserModelID do instalador).
APP_ID = 'ArielRosas.YouTubeClipper'

__all__ = [
    'APP_ID',
    'AppConfig',
    'DownloadConfig',
    'EncoderConfig',
    'GPUVendor',
    'HardwareCapabilities',
    'HardwareProfile',
    'UpdateConfig',
    '__version__',
    # bootstrap
    'bootstrap_config',
    'detect_hardware',
    # hardware
    'get_cached_capabilities',
    # config
    'get_config',
    'get_hardware_capabilities',
    'invalidate_hardware_cache',
    'reset_config',
    'set_config',
]
