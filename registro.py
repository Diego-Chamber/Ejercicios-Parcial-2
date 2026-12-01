from supabase import create_client, Client
# 1. Credenciales de conexion (Sustituir con las de tu proyecto)
URL = "https://yyhdhgmajokgvdjndkty.supabase.co"
KEY = "sb_publishable_sUtlgeuX9AohJmItfC_-gA_uC4zRyIv"
supabase: Client = create_client(URL, KEY)
print("=== SISTEMA DE REGISTRO DE USUSARIOS ===")
correo = input("Ingresa tu correo electronico: ")
contrasena = input ("Crea una contraseña (minimo 6 caracteres): ")
# 2. Registro y envio automatico de correo de verificacion
try:
    respuesta = supabase.auth.sign_up({
        "email": correo,
        "password": contrasena
    })
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correo de verificacion a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrio un error al registrar", error)
