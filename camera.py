"""Camera interface for grayscale quality inspection."""
import cv2
from inspection import inspect

def main():
    camera=cv2.VideoCapture(0)
    try:
        while camera.isOpened():
            ok,frame=camera.read()
            if not ok:break
            gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
            result=inspect(gray.tolist(),80)
            for region in result["defects"]:
                x1,y1,x2,y2=region["box"]
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,0,255),2)
            cv2.imshow("Inspection",frame)
            if cv2.waitKey(1)&255==27:break
    finally:
        camera.release()
        cv2.destroyAllWindows()

if __name__=="__main__":main()

