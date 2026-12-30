def onFrameStart(frame):
    s = op('/project1/simple_texture/serial1')
    m = op('/project1/simple_texture/merge1')
    if s is None or m is None:
        return
    tx = float(m['tx'][0]); ty = float(m['ty'][0])
    x = int(max(55, min(125, 90 + tx * 140)))
    y = int(max(70, min(110, 90 - ty * 80)))
    s.send('%d,%d' % (x, y), terminator='\n')
    return
