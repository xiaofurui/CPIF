from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
from astrbot.api import logger

@register("xiaobaodiaoyu", "筱富瑞钓鱼", "一个简单的钓鱼插件", "1.0.0")
class XiaoBaoDiaoYuPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    @filter.command("菜单")
    async def show_menu(self, event: AstrMessageEvent):
        """显示菜单内容"""
        menu_content = """


    """
        yield event.plain_result(menu_content)

    async def terminate(self):
        """插件卸载或停用时的清理工作"""
        pass
