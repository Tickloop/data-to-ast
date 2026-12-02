# AST Encode

Convert any data into a python program.
A file is a list of bytes. By creating a unique mapping for bytes 0 to 255 to a python AST node, you can encode the data as a python file.

I repeat.

The structure of the python file encodes the data.
For example, a list comprehension is the byte 0x02.

Try yourself!
