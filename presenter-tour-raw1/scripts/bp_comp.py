# composite overlay PNG frames over graded slow drone frames -> PNG/JPG stills or frame list
import sys,cv2,numpy as np
def comp(base,ov):
    o=cv2.imread(ov,cv2.IMREAD_UNCHANGED).astype(np.float32)/255
    if o.shape[2]==3: return (o*255).astype(np.uint8)
    a=o[...,3:]; return ((base.astype(np.float32)/255*(1-a)+o[...,:3]*a)*255+0.5).astype(np.uint8)
if __name__=='__main__':
    drone,ovdir,k,out=sys.argv[1:5]; k=int(k)
    cap=cv2.VideoCapture(drone); cap.set(cv2.CAP_PROP_POS_FRAMES,k); ok,f=cap.read()
    cv2.imwrite(out,comp(f,f'{ovdir}/o_{k:03d}.png'))
