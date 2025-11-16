# 声明：本代码仅供学习和研究目的使用。使用者应遵守以下原则：
# 1. 不得用于任何商业用途。
# 2. 使用时应遵守目标平台的使用条款和robots.txt规则。
# 3. 不得进行大规模爬取或对平台造成运营干扰。
# 4. 应合理控制请求频率，避免给目标平台带来不必要的负担。
# 5. 不得用于任何非法或不当的用途。
#
# 详细许可条款请参阅项目根目录下的LICENSE文件。
# 使用本代码即表示您同意遵守上述原则和LICENSE中的所有条款。

import os
from pathlib import Path
from typing import List


def _load_dy_ids_from_file(file_path: Path) -> List[str]:
    """Load aweme IDs from an external txt file if available."""
    try:
        return [
            line.strip()
            for line in file_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except FileNotFoundError:
        return []
    except OSError:
        return []


# 抖音平台配置
PUBLISH_TIME_TYPE = 0

# 指定DY视频URL列表 (支持多种格式)
# 支持格式:
# 1. 完整视频URL: "https://www.douyin.com/video/7525538910311632128"
# 2. 带modal_id的URL: "https://www.douyin.com/user/xxx?modal_id=7525538910311632128"
# 3. 搜索页带modal_id: "https://www.douyin.com/root/search/python?modal_id=7525538910311632128"
# 4. 短链接: "https://v.douyin.com/drIPtQ_WPWY/"
# 5. 纯视频ID: "7280854932641664319"
DY_SPECIFIED_ID_FILE = Path(
    os.getenv("DY_SPECIFIED_ID_FILE", "data/douyin/csv/content1.txt")
)
_DY_IDS_FROM_FILE = _load_dy_ids_from_file(DY_SPECIFIED_ID_FILE)
if _DY_IDS_FROM_FILE:
    DY_SPECIFIED_ID_LIST = _DY_IDS_FROM_FILE
else:
    DY_SPECIFIED_ID_LIST = [
        "https://www.douyin.com/video/7525538910311632128",
        "https://v.douyin.com/drIPtQ_WPWY/",
        "https://www.douyin.com/user/MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE?from_tab_name=main&modal_id=7525538910311632128",
        "7202432992642387233",
        # ........................
    ]

# 指定DY创作者URL列表 (支持完整URL或sec_user_id)
# 支持格式:
# 1. 完整创作者主页URL: "https://www.douyin.com/user/MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE?from_tab_name=main"
# 2. sec_user_id: "MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE"
DY_CREATOR_ID_FILE = Path(os.getenv("DY_CREATOR_ID_FILE", "data/douyin/csv/uid.txt"))
_DY_CREATOR_IDS_FROM_FILE = _load_dy_ids_from_file(DY_CREATOR_ID_FILE)
if _DY_CREATOR_IDS_FROM_FILE:
    DY_CREATOR_ID_LIST = _DY_CREATOR_IDS_FROM_FILE
else:
    DY_CREATOR_ID_LIST = [
        "https://www.douyin.com/user/MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE?from_tab_name=main",
        "MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE"
        # ........................
    ]

# 是否在 creator 模式下拉取用户视频（默认为 True）
DY_FETCH_CREATOR_VIDEOS = os.getenv("DY_FETCH_CREATOR_VIDEOS", "False").lower() in {"1", "true", "yes", "y"}
