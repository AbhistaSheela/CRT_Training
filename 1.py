#shortest job first 
def sjf_scheduling(burst_times):
    n=len(burst_times)
    burst_times.sort()
    wt=0
    et=0
    for i in range(n):
        wt+=et
        et+=burst_times[i]
    return wt//n
burst_times=[1,2,3,4]
for job in burst_times:
    print(job)
print()
print(sjf_scheduling(burst_times)) 