# importa os lixo inutil, tipo, o time faz o codigo roncar, o rich deixa colorido no meu codigo
import time
import sys
from rich.console import Console
from rich.text import Text

# define as variavel lixo inutil
try:
 target = sys.argv[1]
 timeout = sys.argv[2]
except IndexError:
 print("You need two arguments, the target number and the timeout.")
 print("Example to calculate until 9999 without timeout: python projectbinary.py 9999 0")
 exit()
var = 0 
binvar = 0

# faz o bagulho colorido funcionar
console = Console()

# loop arrombado

while True:
 text = Text()
 if var<=int(target):
  binvar = (bin(var)[2:])
  for num in binvar:
   if num == "0":
    text.append("0",style="red")
   else:
    text.append("1",style="green")
  console.print(text)
  var = (var+1)
  if timeout!=0:
   time.sleep(float(timeout) / 100)
 else:
  break
