from flask import Flask, render_template, request, send_from_directory, abort
##from werkzeug import secure_filename
import shutil
import subprocess
import os
from datetime import datetime

import sys
import time
import logging
import watchdog.events
import watchdog.observers

app = Flask(__name__)

@app.route('/upload', endpoint='func1')
def upload_file():
   return render_template('uploader.html')
	
@app.route('/uploader', methods = ['GET', 'POST'], endpoint='func2')
def upload_file():
   global path
   global folder
   
   if request.method == 'POST':
      f = request.files['file']
      
      #create a folder based on the file name and current datetime
      now = datetime.now()
      dt_string = now.strftime("_%d.%m.%Y.%H.%M.%S")
      folder = str(f.filename) + str(dt_string)
      parent_folder = "C:/Users/HNK/Desktop/Daan_SevenJS_Flask/static"
      path = parent_folder + "/" + folder
      print(path)
      os.mkdir(path)
      
      f.save(path + "/" + f.filename)
      
      # Create a new userSetup.py for Maya
      t = open("userSetup.py", "w")
      t.write("import sys\nsys.path.append ('" + path + "/" + f.filename + "')")
      t.close
      
      return render_template ('rigV3.html', uploadedFile = folder + "/" + f.filename)
      upload_file.__name__ = func.__name__
      
@app.route('/uploaded', methods= ['GET','POST'], endpoint='func3')
def upload_file():
   if request.method == 'POST':
      f = request.files['file']
      f.filename = "jointPositions" + ".json"
      f.save(path + "/" + f.filename)
      print("test")
      print(f.filename)     
      
      ## move the UserSetup.py ##
      os.replace("userSetup.py", "C:/Users/HNK/Documents/maya/2023/scripts/userSetup.py")
      
      ## Call the Maya ##
      #subprocess.call(['C:/Program Files/Autodesk/Maya2023/bin/mayapy.exe', 'C:/Users/HNK/Documents/maya/2023/scripts/AutoRiggerV4.py'])
      scriptPath = "C:/Users/HNK/Documents/maya/2023/scripts/AutoRiggerV6.py"
      pythonCmd = fr"""with open(r'{scriptPath}', 'r') as f:exec(compile(f.read(), 'startupScript', 'exec'), {"{}"}, {"{}"})"""
      newProcess = subprocess.Popen(
			('C:/Program Files/Autodesk/Maya2023/bin/maya.exe', 
			"-command", 
			fr"""python("{pythonCmd}")""", # horrible but it works
			"-noAutoloadPlugins"
			),
			shell=True,
		)

      print(newProcess.returncode)
      print("started")
      newProcess.wait()
      print(newProcess.returncode)
      print("finished")
      ## WatchDog ##
      # src_path = r"C:/Users/HNK/Desktop/Daan_SevenJS_Flask/static"
      # event_handler = Handler()
      # observer = watchdog.observers.Observer()
      # observer.schedule(event_handler, path=src_path, recursive=True)
      # observer.start()
      # try:
      #    while True:
      #       time.sleep(5)
      # except:
      #    observer.stop()
      # observer.join()
      
      
      return render_template ('uploaded.html', uploadedFile = folder)
      upload_file.__name__ = func.__name__
      
# class Handler(watchdog.events.PatternMatchingEventHandler):
#     def __init__(self):
#         # Set the patterns for PatternMatchingEventHandler
#         watchdog.events.PatternMatchingEventHandler.__init__(self, patterns=['*export.fbx'],
#                                                              ignore_directories=False, case_sensitive=False)
 
#     def on_created(self, event):
#         print("Watchdog received created event - % s." % event.src_path)
#         # Event is created, you can process it now
 
#     def on_modified(self, event):
#         print("Watchdog received modified event - % s." % event.src_path)
#         # Event is modified, you can process it now
    
        
#@app.route('/uploadfinished', methods=['GET','POST'], endpoint='func4')
#def upload_file():

      
      
# @app.route('/get-file', methods= ['GET'], endpoint='func4')
# def get_file():
#    # GET FILE FROM PATH
#    print()
#    return ""
  
  
## Development Server ## 
# if __name__ == '__main__':
#    app.run()
#    from waitress import serve
#    serve(app, host="0.0.0.0", port=8080)

## Production Server ## 
def create_app():
   return app