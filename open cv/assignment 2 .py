import cv2
import os 
p = input("enter the path of the img:")

img = cv2.imread(p)


def add_txt():
    position =tuple(map(int, input("enter the initial position x,y: ").split(",")))
    color =tuple(map(int,input("enter the color (b, g, r) as comma separated values e.g. 255,0,0: ").split(",")))
    text = input("enter txt to print on the image:")
    # Convert position and color from string to tuple
    print("this is you requred img thanks")
    p = cv2.putText(img, text, position, cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, color, 2)
    
    cv2.imshow("TEXTING ON THE IMMAGE", p)
    cv2.waitKey(0) 
    cv2.destroyAllWindows()
def circle():
   center = tuple(map(int,input("enter the center cocordinate sep. by comma x,y:").split(",")))
   radius = int(input( "enter the radius :"))
   color =tuple(map(int,input("enter the color (b, g, r) as comma separated values e.g. 255,0,0: ").split(",")))
   thikness = int(input("enter the thikness e.g 1,-1,0 :"))
   print("this is you requred img thanks")
   m = cv2.circle(img, center, radius,color,thikness)
   cv2.imshow("circle on the image",m)
   cv2.waitKey(0)
   cv2.destroyAllWindows()
def line():
   point1 = tuple(map(int,input("enter coordinate of pt1 x,y :").split(",")))
   point2 = tuple(map(int,input("enter coordinate of pt2 x,y :").split(",")))
   color =tuple(map(int,input("enter the color (b, g, r) as comma separated values e.g. 255,0,0: ").split(",")))
   thikness = int(input("enter the thikness e.g 1,-1,0 :"))
   print("this is you requred img thanks")
   p = cv2.line(img,point1, point2, color,thikness )
   cv2.imshow("line on the image", p)
   cv2.waitKey(0) 
   cv2.destroyAllWindows()
def rectangle():
   thikness = int(input("enter the thikness e.g 1,-1,0 :"))
   pt1 = tuple(map(int,input("enter coordinate of pt1 x,y :").split(",")))
   pt2 = tuple(map(int,input("enter coordinate of pt2 x,y :").split(",")))
   color =tuple(map(int,input("enter the color (b, g, r) as comma separated values e.g. 255,0,0: ").split(",")))
   print("this is you requred img thanks")
   p = cv2.rectangle( img,pt1, pt2, color,thikness,)
   cv2.imshow("rectangle on the image", p)
   cv2.waitKey(0) 
   cv2.destroyAllWindows()
if img is None :
    print("enter the vallid image path")
else :
    print("path is valid img is processing..")
    print("do want to  add text or make circle ,line, triangle let me know ")
    q =  input("enter yes or no :").strip().lower()
    
    if q == "yes" :
       
         print ("select the option bellow ")
         print("1. add text in the image ")
         print("2. draw the circle")
         print("3. draw the line")
         print("4. draw  the rectangle")
         x = input("enter the no from 1-4:").strip()
         if x == "1":
            add_txt()
         elif x == "2":
            circle()
         elif x == "3" :
            line()
         elif x == "4" :
            rectangle()
         else: 
          print("enter the vallid no ")
    elif q =="no":
       print("this your input image image")
       cv2.imshow("this is your reqired image", img)
       cv2.waitKey(0)
       cv2.destroyAllWindows()
      