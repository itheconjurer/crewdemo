Call the script with following parameters:

'-v', '--volume' volume in cuft. required. integer

'-b', '--bulky' number of bulky items. optional. integer. default 0

'-s', '--stairs' number of stairs. required. integer

'-l', '--longdistance' if long distance. optional. flag indicates True. defaults to False

Example:

python crew.py -v 550 -b 3 -s 2 (cuft 550, bulky 5, stairs 2, not long distance)

answer:  4

python crew.py -v 320 -s 3 (no bulky, not long distance)

answer: 3

python crew.py -v 490 -s 5

answer: 4

