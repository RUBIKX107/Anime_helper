from fastmcp import FastMCP, Tool
from anime_tools import search_anime

mcp = FastMCP("anime-recommendation")

@mcp.tool()
def recommend_anime(anime_title: str):
    """
    Get anime recommendations based on a title using Jikan API.
    """
    return search_anime(anime_title)

if __name__ == "__main__":
    mcp.run()