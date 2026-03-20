#!/usr/bin/env python3
# coding=utf-8

import os
import sys
import struct
import shutil


def extract_cfg(cfg, out):
    if not os.path.exists(out):
        os.makedirs(out)
    if len(os.listdir(out)) > 0:
        print("out dir must be empty")
        return
    cache0 = {}
    f = open(cfg, "rb")
    i = 0
    while True:
        i += 1
        h = f.read(12)
        if len(h) < 12:
            break
        region, index, fnl = struct.unpack("III", h)
        data = f.read(fnl)
        # print(region, index, fnl, data)
        if region == 0:
            cache0[index] = data
            print(region, index, fnl, data)
        else:
            print(cache0[region], index, fnl, data)
            if region in cache0:
                fn1 = os.path.abspath(os.path.join(out, cache0[region].decode("gbk") + ".idx"))
                fn2 = os.path.abspath(os.path.join(out, cache0[region].decode("gbk") + ".dat"))
                dd = os.path.dirname(fn2)
                if not os.path.exists(dd):
                    os.makedirs(dd)
                if os.path.isfile(dd): # what?
                    os.rename(fn2, fn2 + ".%d.tmp" % i)

                g = open(fn1, "ab+")
                g.write(struct.pack("III", index, fnl+2, 0))
                g.close()

                g = open(fn2, "ab+")
                g.write(struct.pack("H", fnl+2))
                g.write(data)
                g.close()

            else:
                print(region, index, fnl, data) # ????
    f.close()

if __name__ == '__main__':
    print(sys.argv)
    if len(sys.argv) == 3:
        extract_cfg(sys.argv[1], sys.argv[2])
    else:
        cfg1 = r"E:\temp\cfg.0407"
        out1 = r"E:\temp\out-0407"
        shutil.rmtree(out1)
        extract_cfg(cfg1, out1)


