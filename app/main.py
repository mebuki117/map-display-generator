from pathlib import Path

# --- Settings ---

# Top Left Item Frame
start_x = 0
start_y = 11
start_z = 0

# Bottom Right Item Frame
end_x = 14
end_y = 4
end_z = 0

# Size
width = 15
height = 8

# horizontal_axis (x or z)
horizontal_axis = 'x'

# horizontal_dir (1 or -1)
horizontal_dir = 1

# vertical_dir
vertical_dir = -1

# Map ID start number
map_start = 200

# output mcfunction name
outputname = 'map'


# --- do not edit ---

base_dir = Path(__file__).resolve().parent

result_dir = base_dir / 'result'
result_dir.mkdir(exist_ok=True)

output = result_dir / f'{outputname}.mcfunction'

# --- Main ---

if horizontal_axis == 'x':
    expected_end_x = start_x + (width - 1) * horizontal_dir
    expected_end_z = start_z
else:
    expected_end_x = start_x
    expected_end_z = start_z + (width - 1) * horizontal_dir

expected_end_y = start_y + (height - 1) * vertical_dir

print('===== position check =====')
print(f'Start : ({start_x}, {start_y}, {start_z})')
print(f'End : ({end_x}, {end_y}, {end_z})')
print(f'Expected End : ({expected_end_x}, {expected_end_y}, {expected_end_z})')

if (
    end_x != expected_end_x or
    end_y != expected_end_y or
    end_z != expected_end_z
):
    print('WARNING: The specified end position does not match the expected end position based on the given width, height, and directions.')
print()

with open(output, 'w', encoding='utf-8') as f:

    map_id = map_start

    for col in range(width):

        for row in range(height):

            if horizontal_axis == 'x':
                x = start_x + col * horizontal_dir
                z = start_z
            else:
                x = start_x
                z = start_z + col * horizontal_dir

            y = start_y + row * vertical_dir

            cmd = (
                f'data modify entity '
                f'@e[type=item_frame,x={x},y={y},z={z},dx=0,dy=0,dz=0,limit=1] '
                f'Item set value '
                f'{{id:"minecraft:filled_map",Count:1b,tag:{{map:{map_id}}}}}'
            )

            f.write(cmd + '\n')

            map_id += 1

print(f'{map_id-map_start} maps written to {output}')