import cv2 as cv 

density_chars = "@%#*+=-:. "

def grey_valTocharIdx(val: int) -> int:
    return int(val / 255 * (len(density_chars) - 1))

print("\033[2J")
# Cam oject of the video 
cam= cv.VideoCapture(0) 
while True: 
    ret, frame = cam.read(); 
    grey_frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY) # 0 means black and 255 means white
    grey_frame = cv.resize(grey_frame, (120, 60))
    
    art = "\033[H"
    for i in grey_frame: 
        for j in i:         
            art += density_chars[grey_valTocharIdx(j)]
        art += "\n"

    print(art)

    cv.imshow("frame", frame)

    if cv.waitKey(1) == ord('q'):
        break
 
cam.release()
cv.destroyAllWindows()