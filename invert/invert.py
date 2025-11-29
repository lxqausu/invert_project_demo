class Pixel:
    def __init__(self, r=0, g=0, b=0):
        self.r = r
        self.g = g
        self.b = b
class PPM:
    def __init__(self, width=0, height=0, colorset=255):
        self.width = width
        self.height = height
        self.colorset = colorset
        self.data = [[Pixel() for _ in range(width)] for _ in range(height)]       
read_path = "C:\\Users\\ASUS\\Desktop\\Adonis.ppm"
write_path = "C:\\Users\\ASUS\\Desktop\\Adonis-inverted.ppm"
ERR_STATE = 0
ERR_FILE_NOT_FOUND = 1
ERR_WRONG_FORMAT_HEADER = 2  
ERR_ILLEGAL_SIZE = 3
ERR_FILE_BROKEN = 4
ERR_FAILED_TO_WRITE = 5
in_ppm = None
out_ppm = None
def check_error():
    return ERR_STATE
def throw_error(error):
    global ERR_STATE
    ERR_STATE = error
def read():
    global in_ppm
    try:
        file = open(read_path, 'r')
    except FileNotFoundError:
        throw_error(ERR_FILE_NOT_FOUND)
        return None
    format_header = file.readline().strip()
    if format_header != "P3":
        throw_error(ERR_WRONG_FORMAT_HEADER)
        file.close()
        return None
   
    params = file.readline().strip().split()
    if len(params) < 3:
        throw_error(ERR_FILE_BROKEN)
        file.close()
        return None
    try:
        width = int(params[0])
        height = int(params[1])
        colorset = int(params[2])
    except (ValueError, IndexError):
        throw_error(ERR_FILE_BROKEN)
        file.close()
        return None
    
    if width <= 0 or height <= 0:
        throw_error(ERR_ILLEGAL_SIZE)
        file.close()
        return None
    
    in_ppm = PPM(width, height, colorset)
    
    pixel_values = []
    for line in file:
        pixel_values.extend(line.strip().split())
    file.close()
    idx = 0
    for y in range(height):
        for x in range(width):
            if idx + 2 >= len(pixel_values):
                throw_error(ERR_FILE_BROKEN)
                return None
            try:
                r = int(pixel_values[idx])
                g = int(pixel_values[idx+1])
                b = int(pixel_values[idx+2])
            except ValueError:
                throw_error(ERR_FILE_BROKEN)
                return None
       
            in_ppm.data[y][x].r = r
            in_ppm.data[y][x].g = g
            in_ppm.data[y][x].b = b
            idx += 3
    return in_ppm
        
def write():
    if check_error() != 0:
        return
    try:
        file = open(write_path, 'w')
    except IOError:
        throw_error(ERR_FAILED_TO_WRITE)
        return
   
    file.write("P3\n")
    file.write(f"{out_ppm.width} {out_ppm.height}\n")
    file.write(f"{out_ppm.colorset}\n")
    for y in range(out_ppm.height):
        for x in range(out_ppm.width):
            pixel = out_ppm.data[y][x]
            file.write(f"{pixel.r} {pixel.g} {pixel.b}\n")
    file.close()
    
def invert(source_pixel, colorset):
    r = colorset - source_pixel.r
    g = colorset - source_pixel.g
    b = colorset - source_pixel.b
    return Pixel(r, g, b)
def handle():
    global out_ppm
    if check_error() != 0:
        return
        
    out_ppm = PPM(in_ppm.width, in_ppm.height, in_ppm.colorset)
    for y in range(in_ppm.height):
        for x in range(in_ppm.width):
            source_pixel = in_ppm.data[y][x]
            inverted_pixel = invert(source_pixel, in_ppm.colorset)
            out_ppm.data[y][x] = inverted_pixel
def main():
    data = read()
    handle()
    write()
    return 0
if __name__ == "__main__":
    main()