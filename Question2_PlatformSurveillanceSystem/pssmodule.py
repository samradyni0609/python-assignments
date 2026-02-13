import os
import time
import psutil

def CreateLogDirectory(FolderName):
    if not os.path.exists(FolderName):
        try:
            os.mkdir(FolderName)
        except Exception as e:
            return None
    return FolderName


def GetOpenFileCount(proc):
    try:
        files = proc.open_files()
        return len(files)
    except psutil.AccessDenied:
        return "Access Denied"
    except Exception:
        return "NA"


def ProcessScan():

    process_list = []

    
    for proc in psutil.process_iter():
        try:
            proc.cpu_percent()
        except:
            pass

    time.sleep(0.2)

    for proc in psutil.process_iter():
        try:
            info = proc.as_dict(attrs=['pid','name','username','status','create_time'])

            info['create_time'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(info['create_time']))
                
               
            

            info['cpu_percent'] = proc.cpu_percent(None)
            info['memory_percent'] = proc.memory_percent()

           
            info['open_files'] = GetOpenFileCount(proc)

            process_list.append(info)

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    return process_list


def CreateLog(FolderName):

    FolderName = CreateLogDirectory(FolderName)
    if FolderName is None:
        return

    Border = "-" * 60
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    FileName = os.path.join(FolderName,"PSS_%s.log" % timestamp)
                            

    try:
        fobj = open(FileName, "w")

        fobj.write(Border + "\n")
        fobj.write("------ Platform Surveillance System ------\n")
        fobj.write("Log Created At : " + time.ctime() + "\n")
        fobj.write(Border + "\n\n")

        
        fobj.write("CPU Usage : %s %%\n" % psutil.cpu_percent())
        mem = psutil.virtual_memory()
        fobj.write("RAM Usage : %s %%\n" % mem.percent)
        fobj.write(Border + "\n")

      
        data = ProcessScan()

        for proc in data:
            fobj.write("PID : %s\n" % proc.get("pid"))
            fobj.write("Name : %s\n" % proc.get("name"))
            fobj.write("User : %s\n" % proc.get("username"))
            fobj.write("Status : %s\n" % proc.get("status"))
            fobj.write("Start Time : %s\n" % proc.get("create_time"))
            fobj.write("CPU %% : %.2f\n" % proc.get("cpu_percent"))
            fobj.write("Memory %% : %.2f\n" % proc.get("memory_percent"))

            open_files = proc.get("open_files")
            fobj.write("Open Files : %s\n" % open_files)

            fobj.write(Border + "\n")

        fobj.write("------------ End of Log File -------------\n")
        fobj.write(Border + "\n")

        fobj.close()

    except Exception:
        pass
