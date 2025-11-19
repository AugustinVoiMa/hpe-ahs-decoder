#!/usr/bin/python

import os
import gzip

filename=""

output_dir=""

assert filename != "" and output_dir != "", "Please enter input file and output directory in the python script"


os.makedirs(output_dir, exist_ok=True)

zbb_files=[]

with open(filename, 'rb') as f:
    while True:
        current_pos = f.tell()
        # Read magic num
        header=bytes()
        header += f.read(4)
        if len(header)==0:
            break
        if current_pos > 0:
            print()
        print("**********************")
        print(f"0x{hex(current_pos)}: ", end='')
        
        assert header.decode()=="ABJR", f"Expected magic number ABJR. Decoded header:\n {header}."
    
        # unknown bytes
        header += f.read(4)
    
        # decode data_size
        header += f.read(8)
        
        data_size=int.from_bytes(header[-8:], "little")
        
        # unknown bytes
        header += f.read(4)
        
        # decode filename
        header += f.read(0x60)
        
        filename_bytes = header[-0x60:]
        name_len = filename_bytes.find(0)
        filename_bytes=filename_bytes[:name_len]
        
        filename = filename_bytes.decode()
        
        print(filename,f"with size: {data_size} bytes.")
        
        out_path = os.path.join(output_dir, filename)
        magic=f.read(2)
        data=magic+f.read(data_size-2)
        
        with open(out_path, 'wb') as outf:    
            outf.write(data)
        
        print(f"=> extracted to {out_path}.")
        
        if magic == b'\x1f\x8b': #gzip
            with open(out_path+'x', 'wb') as fout:
                fout.write(gzip.decompress(data))
                print(f" + decompressed to {out_path}x")
