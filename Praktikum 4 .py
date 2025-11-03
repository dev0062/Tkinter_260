
import tkinter as tk 
root = tk.Tk()

output_var = tk.StringVar()
output_var.set("Hasil akan muncul di sini.")

def Hasilprediksi ():
   output_var.set("Hasil perdiksi: Teknologi Informasi")
        
var = tk.StringVar()
label = tk.Label(root, textvariable=var, relief=tk.RAISED)
var.set("Aplikasi Prediksi Prodi Pilihan")
label.pack(pady=10)



for i in range(10):
    frame = tk.Frame(root)   
    frame.pack(pady=5)     
     
    L1 = tk.Label(frame, text=f"Nilai Matapelajaran {i+1}:")
    L1.pack(side=tk.LEFT)

    E1 = tk.Entry(frame, bd=5)
    E1.pack(side=tk.LEFT)

button = tk.Button (root, text="Hasil Prediksi", command=Hasilprediksi)
button.pack(pady=15)


label= tk.Label(
    root, 
    textvariable=output_var, 
    relief=tk.SUNKEN, 
    font=('Arial', 12)
)
label.pack(pady=10)

root.mainloop()


