# Gentle blur of the whole background; the main person stays sharp with a soft edge.
# Usage: python3 scripts/blur_full.py CUT.mp4 OUT.mp4 pose_landmarker_full.task 14   (sigma 14 on a 2160 wide source; scale it to the width, 7 at 1080). Writes video only; render it with "muted": true and music.
import sys, subprocess, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
src, dst, model, sigma = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
p=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().split(',')
W,H=int(p[0]),int(p[1]); SW,SH=W//4,H//4
lm=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=model),
  running_mode=vision.RunningMode.VIDEO,num_poses=2,output_segmentation_masks=True,min_pose_detection_confidence=0.4,min_tracking_confidence=0.4))
def frames():
  rd=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
  while True:
    b=rd.stdout.read(W*H*3)
    if len(b)<W*H*3: return
    yield np.frombuffer(b,np.uint8).reshape(H,W,3)
masks=[]
for i,f in enumerate(frames()):
  small=cv2.resize(f,(SW,SH))
  r=lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(small,cv2.COLOR_BGR2RGB)),int(i*1000/30))
  ms=[np.squeeze(m.numpy_view()) for m in (r.segmentation_masks or [])]
  if ms:
    big=max(ms,key=lambda m:(m>0.5).sum())
    bm=(big>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(bm)
    if n>1: bm=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
    m=np.where(bm>0,big,0).astype(np.float32)
  else:
    m=masks[-1] if masks else np.zeros((SH,SW),np.float32)
  masks.append(m)
M=np.array(masks); N=len(M)
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
for i,f in enumerate(frames()):
  k=M[max(0,i-2):i+3].mean(axis=0)
  k=cv2.dilate(k,np.ones((5,5),np.uint8))
  k=cv2.GaussianBlur(k,(0,0),3).clip(0,1)
  k=cv2.resize(k,(W,H))[:,:,None]
  half=cv2.resize(f,(W//2,H//2))
  bl=cv2.resize(cv2.GaussianBlur(half,(0,0),sigma/2),(W,H)).astype(np.float32)
  out=(f.astype(np.float32)*k+bl*(1-k)).clip(0,255).astype(np.uint8)
  wr.stdin.write(out.tobytes())
wr.stdin.close(); wr.wait(); print('frames',N)
