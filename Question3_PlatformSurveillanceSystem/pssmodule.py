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

def GetMemoryDetails(proc):
    try:
        mem_info = proc.memory_info()
        rss = mem_info.rss / (1024 * 1024)   
        vms = mem_info.vms / (1024 * 1024)   
        percent = proc.memory_percent()

        return round(rss, 2), round(vms, 2), round(percent, 2)

    except psutil.AccessDenied:
        return "Access Denied", "Access Denied", "Access Denied"
    except Exception:
        return "NA", "NA", "NA"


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
            info = proc.as_dict(attrs=['pid', 'name' ])
                

           
            info['threads'] = GetThreadCount(proc)
            info['open_files'] = GetOpenFileCount(proc)

            
            rss, vms, percent = GetMemoryDetails(proc)
            info['rss'] = rss
            info['vms'] = vms
            info['memory_percent'] = percent

            process_list.append(info)

        except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess):
            continue
                
                
    process_list = sorted( process_list,key=lambda x: x['memory_percent']if isinstance(x['memory_percent'], float) else 0,reverse=True)
       

    return process_list[:10]

def CreateLog(FolderName):

    FolderName = CreateLogDirectory(FolderName)
    if FolderName is None:
        return

    Border = "-" * 60
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    FileName = os.path.join(FolderName,"PSS_%s.log" % timestamp)
                            

    try:
        with open(FileName, "w") as fobj:

            fobj.write(Border + "\n")
            fobj.write("------ Platform Surveillance System ------\n")
            fobj.write("Log Created At : " + time.ctime() + "\n")
            fobj.write(Border + "\n\n")

            fobj.write("Top 10 Memory Consuming Processes\n")
            fobj.write(Border + "\n")

            data = ProcessScan()

            for proc in data:
                fobj.write("Process Name : %s\n" % proc.get("name"))
                fobj.write("PID : %s\n" % proc.get("pid"))
                fobj.write("Threads : %s\n" % proc.get("threads"))
                fobj.write("Open Files : %s\n" % proc.get("open_files"))
                fobj.write("RSS (MB) : %s\n" % proc.get("rss"))
                fobj.write("VMS (MB) : %s\n" % proc.get("vms"))
                fobj.write("Memory %% : %s\n" % proc.get("memory_percent"))
                fobj.write(Border + "\n")

            fobj.write("------------ End of Log File -------------\n")
            fobj.write(Border + "\n")

    except Exception:
        pass
