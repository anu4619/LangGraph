
import inspect
from crewai_tools import YoutubeChannelSearchTool

print("Constructor:")
print(inspect.getsource(YoutubeChannelSearchTool.__init__))

print("\nAdd method:")
print(inspect.getsource(YoutubeChannelSearchTool.add))