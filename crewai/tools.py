
from crewai_tools import YoutubeChannelSearchTool
from crewai_tools.rag.data_types import DataType

# Initialize without passing a channel handle
yt_tool = YoutubeChannelSearchTool()

# Bypass the overridden add() method
# and directly use the RAG adapter.
yt_tool.adapter.add(
    "https://www.youtube.com/@IBMTechnology",
    data_type=DataType.YOUTUBE_CHANNEL
)