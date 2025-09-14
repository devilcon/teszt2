ROOT = "d:/ymir work/ui/aslan/dungeoninfo/minimap/"
GOLD_COLOR	= 0xFFFEE3AE

window = {
	"name" : "DungeoninfoMiniMap",
	"x" : SCREEN_WIDTH - 140, "y" : -3, "width" : 144, "height" : 144,
	"children" :
	(
		{
			"name" : "OpenWindow", "type" : "window", "x" : 0, "y" : 0, "width" : 144, "height" : 144,
			"children" :
			(
				{ "name" : "RotateGaugeBackground", "type" : "image", "x" : 13, "y" : 9, "image" : ROOT + "stage_gauge_background.tga" },
				{ "name" : "RotateGauge", "type" : "expanded_image", "x" : 0, "y" : 0, "horizontal_align" : "center",  "vertical_align" : "center",  "image" : ROOT + "stage_gauge_green.tga" },
				{ "name" : "BaseBoard", "type" : "image", "x" : 0, "y" : 0, "image" : ROOT + "base_board.tga", },
				
				{ "name" : "StageText", "type" : "text", "x" : 0, "y" : 38, "horizontal_align" : "center", "text_horizontal_align" : "center", "fontsize":"LARGE",  "color" : GOLD_COLOR },
									
				{ "name" : "SlideTextWindow", "type" : "window", "x" : 24, "y" : 60, "width" : 97, "height" : 18, },
				{ "name" : "SlideTextShadow", "type" : "image", "x" : 23, "y" : 59, "image" : ROOT + "infotext_shadow.tga" },
				
				{ "name" : "CountGauge", "type" : "expanded_image", "x" : 20, "y" : 82, "image" : ROOT + "gauge_normal.tga" },
				{ "name" : "CountText", "type" : "text", "x" : 0, "y" : 82, "horizontal_align" : "center", "text_horizontal_align" : "center", "outline" : 1, "color" : GOLD_COLOR },
			),
		},
	),
}
