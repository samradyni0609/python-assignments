import os
import time
import psutil

def CreateLogDirectory(FolderName):
    try:
        if not os.path.exists(FolderName):
            os.mkdir(FolderName)
        return FolderName
    except Exception:
        return None

def GetOpenFileCount(proc):
    try:
        return len(proc.open_files())
    except psutil.AccessDenied:
        return "Access Denied"
    except Exception:
        return "NA"


def GetThreadCount(proc):
    try:
        return proc.num_threads()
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
            info = proc.as_dict(attrs=['pid','name','username','status','create_time' ])

            try:
                info['create_time'] = time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(info['create_time']))
                    
            except:
                info['create_time'] = "NA"

            info['cpu_percent'] = proc.cpu_percent(None)
            info['memory_percent'] = proc.memory_percent()

            # Thread & Open file monitoring
            info['threads'] = GetThreadCount(proc)
            info['open_files'] = GetOpenFileCount(proc)

            process_list.append(info)

        except (psutil.NoSuchProcess, psutil.AccessDenied,psutil.ZombieProcess):
            continue
               
                
            

    return process_list

def CreateLog(FolderName):

    FolderName = CreateLogDirectory(FolderName)
    if FolderName is None:
        return

    Border = "-"*60
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    FileName = os.path.join(FolderName, "PSS_%s.log" % timestamp)
                           

    try:
        with open(FileName, "w") as fobj:

            fobj.write(Border + "\n")
            fobj.write("------ Platform Surveillance System ------\n")
            fobj.write("Log Created At : " + time.ctime() + "\n")
            fobj.write(Border + "\n\n")

            fobj.write("CPU Usage : %s %%\n" % psutil.cpu_percent())
            mem = psutil.virtual_memory()
            fobj.write("RAM Usage : %s %%\n" % mem.percent)
            fobj.write(Border + "\n\n")

    
            data = ProcessScan()

            for proc in data:
                fobj.write("Process Name : %s\n" % proc.get("name"))
                fobj.write("PID : %s\n" % proc.get("pid"))
                fobj.write("User : %s\n" % proc.get("username"))
                fobj.write("Status : %s\n" % proc.get("status"))
                fobj.write("Start Time : %s\n" % proc.get("create_time"))
                fobj.write("CPU %% : %.2f\n" % proc.get("cpu_percent"))
                fobj.write("Memory %% : %.2f\n" % proc.get("memory_percent"))
                fobj.write("Threads : %s\n" % proc.get("threads"))
                fobj.write("Open Files : %s\n" % proc.get("open_files"))
                fobj.write(Border + "\n")

            fobj.write("------------ End of Log File -------------\n")
            fobj.write(Border + "\n")

    except Exception:
        pass
