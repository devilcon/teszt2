import os

FILE_NAME = "shop/price_list.txt"
PRICE_DICT = {}


def read_prices():
	if not os.path.exists(os.path.dirname(FILE_NAME)):
		os.makedirs(os.path.dirname(FILE_NAME))

	try:
		f = open(FILE_NAME, "r")
	except IOError:
		f = open(FILE_NAME, "w+")

	lines = [line.strip() for line in f if line.strip()]  # üres sorok kiszűrése
	f.close()

	for line in lines:
		parts = line.split("\t")
		if len(parts) != 2:
			continue  # rossz formátumú sor, átugorjuk

		try:
			vnum = int(parts[0])
			price = int(parts[1])
		except ValueError:
			continue

		PRICE_DICT[vnum] = price



def write_price_list():
	f = open(FILE_NAME, "w")

	for index, price in PRICE_DICT.iteritems():
		f.write("%d\t%d\n" % (index, price))

	f.close()
