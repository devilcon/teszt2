#favor manter essa linha

# width = 122
width = 20
# height = 50
height = 33+33+33+33
# height = 153 +28

window = {
	"name":"InventoryWindow",
	"x":0,
	"y":0,
	"style":("movable", "float",),
	"width":width,
	"height":height,
	"children":
	(
		{
			"name":"board",
			"type":"board",
			"style":("attach",),
			"x":0,
			"y":0,
			"width":width,
			"height":height,
			"children" :
			(
				{
					"name" : "Costume_Tab_01",
					"type" : "radio_button",
					"x" : 20,
					"y" : 33+33+25,
					"default_image" : "d:/ymir work/ui/inventory_buttons/eqtabclosed.dds",
					"over_image" : "d:/ymir work/ui/inventory_buttons/eqtabclosed.dds",
					"down_image" : "d:/ymir work/ui/inventory_buttons/eqtabopen.dds",
					"tooltip_text" : "Felszerelés leltár",
					"children" :
					(
						{
							"name" : "Equipment_Tab_01_Print",
							"type" : "text",
							"x" : 0,
							"y" : 0,
							"all_align" : "center",
							"text" : "I",
						},
					),
				},
			),
		},
	),
}