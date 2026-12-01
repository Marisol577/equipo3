"""


CREATE DATABASE IF NOT EXISTS alerta_temprana CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE alerta_temprana;

DROP TABLE IF EXISTS calificaciones;
DROP TABLE IF EXISTS control_docente;
DROP TABLE IF EXISTS reportes_alerta;
DROP TABLE IF EXISTS justificantes;
DROP TABLE IF EXISTS asistencia;
DROP TABLE IF EXISTS alumnos;
DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS grados;

CREATE TABLE grados (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL UNIQUE,
  total_alumnos INT DEFAULT 0
);

CREATE TABLE usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(200) NOT NULL,
  usuario VARCHAR(100) NOT NULL UNIQUE,
  password VARCHAR(100) NOT NULL,
  rol VARCHAR(20) NOT NULL DEFAULT 'docente',
  grupo_asignado VARCHAR(100) DEFAULT ''
);

CREATE TABLE alumnos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  grado_id INT NOT NULL,
  numero_lista INT NOT NULL,
  nombre_completo VARCHAR(200) NOT NULL,
  FOREIGN KEY (grado_id) REFERENCES grados(id)
);

CREATE TABLE asistencia (
  id INT AUTO_INCREMENT PRIMARY KEY,
  alumno_id INT NOT NULL,
  fecha DATE NOT NULL,
  hora_llegada VARCHAR(20) DEFAULT '',
  estado VARCHAR(20) DEFAULT 'Asistio',
  tiene_incidencia TINYINT(1) DEFAULT 0,
  UNIQUE KEY uk_asistencia (alumno_id, fecha),
  FOREIGN KEY (alumno_id) REFERENCES alumnos(id)
);

CREATE TABLE justificantes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  alumno_nombre VARCHAR(200) NOT NULL,
  grado_grupo VARCHAR(100),
  docente VARCHAR(200),
  fecha_falta DATE,
  num_dias INT DEFAULT 1,
  motivo VARCHAR(100),
  descripcion TEXT,
  tutor VARCHAR(200),
  telefono VARCHAR(20),
  fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE reportes_alerta (
  id INT AUTO_INCREMENT PRIMARY KEY,
  alumno_nombre VARCHAR(200) NOT NULL,
  grado_grupo VARCHAR(100),
  docente VARCHAR(200),
  fecha DATE,
  tipo VARCHAR(100),
  nivel_riesgo VARCHAR(20),
  descripcion TEXT,
  accion_propuesta TEXT,
  generar_apercibimiento TINYINT(1) DEFAULT 0,
  generar_plan TINYINT(1) DEFAULT 0,
  fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE control_docente (
  id INT AUTO_INCREMENT PRIMARY KEY,
  docente VARCHAR(200),
  materia_grupo VARCHAR(100),
  estado VARCHAR(20),
  fecha_hora DATETIME
);

CREATE TABLE calificaciones (
  id INT AUTO_INCREMENT PRIMARY KEY,
  alumno_nombre VARCHAR(200) NOT NULL,
  grado_grupo VARCHAR(100),
  docente VARCHAR(200),
  materia VARCHAR(100),
  bimestre VARCHAR(20),
  calificacion DECIMAL(4,1) DEFAULT 0,
  comentario TEXT,
  fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO grados (id, nombre, total_alumnos) VALUES
(1, '1° Primaria', 10),
(2, '2° Primaria', 10),
(3, '3° Primaria', 10),
(4, '4° Primaria', 10),
(5, '5° Primaria', 10),
(6, '6° Primaria', 10);

INSERT INTO usuarios (id, nombre, usuario, password, rol, grupo_asignado) VALUES
(1, 'Director', 'director', 'DIR123', 'director', ''),
(2, 'Profa. Ana', 'ana.1a', 'ANA-1A-2026', 'docente', '1° Primaria'),
(3, 'Profe. Luis', 'luis.2a', 'LUIS-2A-2026', 'docente', '2° Primaria'),
(4, 'Profa. Maria', 'maria.3a', 'MARIA-3A-2026', 'docente', '3° Primaria'),
(5, 'Profe. Jose', 'jose.4a', 'JOSE-4A-2026', 'docente', '4° Primaria'),
(6, 'Profe. Pedro', 'pedro.5a', 'PEDRO-5A-2026', 'docente', '5° Primaria'),
(7, 'Profa. Sofia', 'sofia.6a', 'SOFIA-6A-2026', 'docente', '6° Primaria');

INSERT INTO alumnos (id, grado_id, numero_lista, nombre_completo) VALUES
(1, 1, 1, 'Juan Perez Lopez'),
(2, 1, 2, 'Maria Lopez Garcia'),
(3, 1, 3, 'Carlos Ruiz Hernandez'),
(4, 1, 4, 'Ana Sofia Torres Diaz'),
(5, 1, 5, 'Luis Gomez Sanchez'),
(6, 1, 6, 'Sofia Ramirez Cruz'),
(7, 1, 7, 'Diego Alvarez Reyes'),
(8, 1, 8, 'Valeria Castro Mendez'),
(9, 1, 9, 'Miguel Herrera Vega'),
(10, 1, 10, 'Camila Jimenez Rojas'),
(11, 2, 1, 'Andres Morales Flores'),
(12, 2, 2, 'Daniela Ortiz Pena'),
(13, 2, 3, 'Jorge Salinas Campos'),
(14, 2, 4, 'Fernanda Delgado Soto'),
(15, 2, 5, 'Ricardo Vargas Leon'),
(16, 2, 6, 'Paula Navarro Aguilar'),
(17, 2, 7, 'Emiliano Reyes Luna'),
(18, 2, 8, 'Isabella Mendoza Ortiz'),
(19, 2, 9, 'Mateo Herrera Cruz'),
(20, 2, 10, 'Lucia Fernandez Ortiz'),
(21, 3, 1, 'Pedro Martinez Luna'),
(22, 3, 2, 'Elena Vazquez Torres'),
(23, 3, 3, 'Sebastian Cruz Ramos'),
(24, 3, 4, 'Renata Lopez Mendoza'),
(25, 3, 5, 'Gabriel Soto Hernandez'),
(26, 3, 6, 'Victoria Jimenez Vega'),
(27, 3, 7, 'Leonardo Diaz Campos'),
(28, 3, 8, 'Martina Rojas Pena'),
(29, 3, 9, 'Alejandro Castro Reyes'),
(30, 3, 10, 'Regina Morales Diaz'),
(31, 4, 1, 'Santiago Flores Garcia'),
(32, 4, 2, 'Ximena Aguilar Lopez'),
(33, 4, 3, 'Bruno Navarro Cruz'),
(34, 4, 4, 'Zoe Ramirez Soto'),
(35, 4, 5, 'Iker Mendoza Luna'),
(36, 4, 6, 'Alondra Torres Pena'),
(37, 4, 7, 'Gael Ortiz Hernandez'),
(38, 4, 8, 'Danna Vega Morales'),
(39, 4, 9, 'Thiago Sanchez Reyes'),
(40, 4, 10, 'Aitana Leon Jimenez'),
(41, 5, 1, 'Maximiliano Pena Diaz'),
(42, 5, 2, 'Carolina Soto Reyes'),
(43, 5, 3, 'Felipe Garcia Cruz'),
(44, 5, 4, 'Natalia Herrera Lopez'),
(45, 5, 5, 'Omar Alvarez Torres'),
(46, 5, 6, 'Julieta Mendez Campos'),
(47, 5, 7, 'Rodrigo Vega Soto'),
(48, 5, 8, 'Andrea Diaz Flores'),
(49, 5, 9, 'Ivan Cruz Pena'),
(50, 5, 10, 'Monica Reyes Aguilar'),
(51, 6, 1, 'Kevin Lopez Ramos'),
(52, 6, 2, 'Bianca Torres Mendez'),
(53, 6, 3, 'Alan Sanchez Vega'),
(54, 6, 4, 'Samantha Ortiz Luna'),
(55, 6, 5, 'Eduardo Jimenez Cruz'),
(56, 6, 6, 'Karla Herrera Diaz'),
(57, 6, 7, 'Oscar Mendoza Reyes'),
(58, 6, 8, 'Liliana Pena Torres'),
(59, 6, 9, 'Hugo Delgado Lopez'),
(60, 6, 10, 'Diana Vargas Soto');

INSERT INTO asistencia (alumno_id, fecha, hora_llegada, estado, tiene_incidencia) VALUES
(1, CURDATE(), '07:58:00', 'Asistio', 0),
(2, CURDATE(), '08:02:00', 'Asistio', 0),
(3, CURDATE(), '', 'Falto', 0),
(4, CURDATE(), '08:15:00', 'Retardo', 0),
(11, CURDATE(), '08:00:00', 'Asistio', 0),
(12, CURDATE(), '', 'Falto', 0),
(21, CURDATE(), '08:01:00', 'Asistio', 0),
(31, CURDATE(), '07:59:00', 'Asistio', 0),
(41, CURDATE(), '08:00:00', 'Asistio', 0),
(51, CURDATE(), '08:03:00', 'Asistio', 0);

INSERT INTO justificantes (alumno_nombre, grado_grupo, docente, fecha_falta, num_dias, motivo, descripcion, tutor, telefono) VALUES
('Carlos Ruiz Hernandez', '1° Primaria', 'Profa. Ana', CURDATE(), 1, 'Enfermedad', 'Gripe, fiebre', 'Mama de Carlos', '5512345678'),
('Daniela Ortiz Pena', '2° Primaria', 'Profe. Luis', CURDATE(), 2, 'Cita médica', 'Cita con pediatra', 'Papa de Daniela', '5598765432');

INSERT INTO reportes_alerta (alumno_nombre, grado_grupo, docente, fecha, tipo, nivel_riesgo, descripcion, accion_propuesta, generar_apercibimiento, generar_plan) VALUES
('Carlos Ruiz Hernandez', '1° Primaria', 'Profa. Ana', CURDATE(), 'Inasistencia', 'Alto', 'Falta 3 veces en la semana', 'Hablar con tutor y plan de recuperacion', 1, 1),
('Daniela Ortiz Pena', '2° Primaria', 'Profe. Luis', CURDATE(), 'No entrega tareas', 'Medio', 'No entrega tareas 2 veces', 'Reforzamiento en clase', 0, 1);

INSERT INTO control_docente (docente, materia_grupo, estado, fecha_hora) VALUES
('Profa. Ana L.', 'Matemáticas 1° Primaria', 'Asistencia', NOW()),
('Profe. Luis G.', 'Español 2° Primaria', 'Asistencia', NOW()),
('Profa. Maria P.', 'Ciencias 3° Primaria', 'Retardo', NOW()),
('Profe. Jose T.', 'Historia 4° Primaria', 'Asistencia', NOW()),
('Profe. Pedro M.', 'Matemáticas 5° Primaria', 'Falta', NOW()),
('Profa. Sofia R.', 'Español 6° Primaria', 'Asistencia', NOW());

INSERT INTO calificaciones (alumno_nombre, grado_grupo, docente, materia, bimestre, calificacion, comentario) VALUES
('Juan Perez Lopez', '1° Primaria', 'Profa. Ana', 'Español', '1er Bimestre', 9.0, 'Buen avance'),
('Carlos Ruiz Hernandez', '1° Primaria', 'Profa. Ana', 'Matemáticas', '1er Bimestre', 7.5, 'Necesita apoyo'),
('Daniela Ortiz Pena', '2° Primaria', 'Profe. Luis', 'Español', '1er Bimestre', 8.5, '');

"""



import tkinter as tk
from tkinter import messagebox, ttk, filedialog
from datetime import datetime
import mysql.connector
import os
import shutil
import webbrowser

try:
    import openpyxl
except:
    openpyxl = None

def conectar():
    return mysql.connector.connect(host="localhost", user="root", password="", database="alerta_temprana")

# ============ CREAR CUENTA - CON APROBACIÓN ============

def asegurar_columna_estado():
    con = None
    try:
        con = conectar()
        cur = con.cursor()
        cur.execute("SHOW COLUMNS FROM usuarios LIKE 'estado'")
        if not cur.fetchone():
            cur.execute(
                "ALTER TABLE usuarios ADD COLUMN estado VARCHAR(20) NOT NULL DEFAULT 'aprobado'"
            )
        cur.execute(
            "UPDATE usuarios SET estado='aprobado' "
            "WHERE estado IS NULL OR TRIM(estado)=''"
        )
        con.commit()
    except Exception as e:
        print("Error al preparar la columna estado:", e)
    finally:
        if con is not None and con.is_connected():
            con.close()

def cargar_datos_db():
    global GRADOS, GRADO_IDS, datos
    asegurar_columna_estado()
    con = conectar(); cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM grados ORDER BY id")
    grados_db = cur.fetchall()
    GRADOS = {}; GRADO_IDS = {}; datos = {}
    for g in grados_db:
        cur.execute("SELECT id, numero_lista, nombre_completo FROM alumnos WHERE grado_id=%s ORDER BY numero_lista", (g['id'],))
        alumnos = cur.fetchall()
        GRADOS[g['nombre']] = [f"{a['numero_lista']} {a['nombre_completo']}" for a in alumnos]
        GRADO_IDS[g['nombre']] = {f"{a['numero_lista']} {a['nombre_completo']}": a['id'] for a in alumnos}
        datos[g['nombre'].split()[0]] = g['total_alumnos']
    con.close()
    return GRADOS

def cargar_nombres_alumnos():
    try:
        con = conectar(); cur = con.cursor(dictionary=True)
        cur.execute("SELECT nombre_completo FROM alumnos ORDER BY nombre_completo")
        nombres = [r['nombre_completo'] for r in cur.fetchall()]
        con.close(); return nombres
    except:
        nombres=[]
        for g in GRADOS.values():
            for a in g:
                nombres.append(a.split(" ",1)[1] if " " in a else a)
        return nombres

# ============ CARGA MASIVA EXCEL - ALUMNOS + DOCENTES EN EL MISMO EXCEL ============
def cargar_masiva_excel(ruta_excel, lbl_status=None):
    if openpyxl is None:
        messagebox.showerror("Falta librería", "Instala openpyxl: pip install openpyxl")
        return False
    try:
        wb = openpyxl.load_workbook(ruta_excel, data_only=True)
        tiene_alumnos = "Alumnos" in wb.sheetnames
        tiene_docentes = "Docentes" in wb.sheetnames
        if not tiene_alumnos and not tiene_docentes:
            ws_alumnos = wb.active; ws_docentes = None; tiene_alumnos = True
        else:
            ws_alumnos = wb["Alumnos"] if tiene_alumnos else None
            ws_docentes = wb["Docentes"] if tiene_docentes else None
        datos_excel = []; datos_docentes = []
        if ws_alumnos is not None:
            filas = list(ws_alumnos.iter_rows(values_only=True))
            if filas:
                header = [str(c).strip().lower() if c else "" for c in filas[0]]
                idx_grado = -1; idx_num = -1; idx_nombre = -1
                for i, h in enumerate(header):
                    if "grado" in h: idx_grado = i
                    if "numero" in h or "lista" in h or "no." in h: idx_num = i
                    if "nombre" in h: idx_nombre = i
                if idx_grado==-1 or idx_nombre==-1:
                    messagebox.showerror("Formato", "La pestaña Alumnos debe tener: Grado | Numero_Lista | Nombre_Completo en la fila 1")
                    return False
                for fila in filas[1:]:
                    if fila[idx_nombre] is None or str(fila[idx_nombre]).strip()=="": continue
                    grado = str(fila[idx_grado]).strip() if fila[idx_grado] else ""
                    nombre = str(fila[idx_nombre]).strip()
                    try: num = int(fila[idx_num]) if idx_num is not None and idx_num != -1 and fila[idx_num] is not None else 0
                    except: num = 0
                    datos_excel.append((grado, num, nombre))
        if ws_docentes is not None:
            filas2 = list(ws_docentes.iter_rows(values_only=True))
            if filas2:
                header2 = [str(c).strip().lower() if c else "" for c in filas2[0]]
                idx_nom = idx_usu = idx_pass = idx_rol = idx_grupo = -1
                for i, h in enumerate(header2):
                    if "nombre" in h: idx_nom = i
                    elif "usuario" in h: idx_usu = i
                    elif "password" in h or "contraseña" in h or "contrasena" in h: idx_pass = i
                    elif "rol" in h: idx_rol = i
                    elif "grupo" in h: idx_grupo = i
                if idx_nom==-1 or idx_usu==-1:
                    messagebox.showerror("Formato", "La pestaña Docentes debe tener: Nombre | Usuario | Password | Rol | Grupo_Asignado en la fila 1")
                    return False
                for fila in filas2[1:]:
                    if fila[idx_nom] is None or fila[idx_usu] is None: continue
                    if str(fila[idx_nom]).strip()=="" or str(fila[idx_usu]).strip()=="": continue
                    nombre_d = str(fila[idx_nom]).strip()
                    usuario_d = str(fila[idx_usu]).strip().lower()
                    password_d = str(fila[idx_pass]).strip() if idx_pass!=-1 and fila[idx_pass] is not None else "1234"
                    rol_d = str(fila[idx_rol]).strip().lower() if idx_rol!=-1 and fila[idx_rol] is not None else "docente"
                    grupo_d = str(fila[idx_grupo]).strip() if idx_grupo!=-1 and fila[idx_grupo] is not None else ""
                    datos_docentes.append((nombre_d, usuario_d, password_d, rol_d, grupo_d))
        if not datos_excel and not datos_docentes:
            messagebox.showwarning("Sin datos", "No encontré alumnos ni docentes en el Excel"); return False
        if datos_excel:
            if not messagebox.askyesno("¿Borrar todo?", f"Se van a BORRAR todos los alumnos actuales y se van a cargar {len(datos_excel)} alumnos nuevos del Excel.\nY se van a cargar/actualizar {len(datos_docentes)} docentes del mismo Excel.\n¿Estás seguro?"):
                return False
        con = conectar(); cur = con.cursor()
        if datos_excel:
            cur.execute("DELETE FROM asistencia")
            cur.execute("DELETE FROM alumnos")
            contadores = {}
            for grado, num, nombre in datos_excel:
                cur.execute("SELECT id FROM grados WHERE nombre=%s", (grado,))
                r = cur.fetchone()
                if r: gid = r[0]
                else:
                    cur.execute("INSERT INTO grados (nombre, total_alumnos) VALUES (%s,0)", (grado,))
                    gid = cur.lastrowid
                if num == 0:
                    contadores[grado] = contadores.get(grado, 0) + 1
                    num = contadores[grado]
                else:
                    cur.execute("SELECT id FROM alumnos WHERE grado_id=%s AND numero_lista=%s", (gid, num))
                    if cur.fetchone():
                        contadores[grado] = contadores.get(grado, 0) + 1
                        num = 1000 + contadores[grado]
                cur.execute("INSERT INTO alumnos (grado_id, numero_lista, nombre_completo) VALUES (%s,%s,%s)", (gid, num, nombre))
            cur.execute("UPDATE grados g SET total_alumnos = (SELECT COUNT(*) FROM alumnos a WHERE a.grado_id=g.id)")
        for nombre_d, usuario_d, password_d, rol_d, grupo_d in datos_docentes:
            cur.execute("SELECT id FROM usuarios WHERE usuario=%s", (usuario_d,))
            if cur.fetchone():
                cur.execute("UPDATE usuarios SET nombre=%s, password=%s, rol=%s, grupo_asignado=%s, estado='aprobado' WHERE usuario=%s", (nombre_d, password_d, rol_d, grupo_d, usuario_d))
            else:
                cur.execute("INSERT INTO usuarios (nombre, usuario, password, rol, grupo_asignado, estado) VALUES (%s,%s,%s,%s,%s,'aprobado')", (nombre_d, usuario_d, password_d, rol_d, grupo_d))
        con.commit(); con.close()
        cargar_datos_db()
        messagebox.showinfo("Listo", f"Carga masiva exitosa: {len(datos_excel)} alumnos + {len(datos_docentes)} docentes cargados del mismo Excel.")
        if lbl_status: lbl_status.config(text=f"✅ {len(datos_excel)} alumnos + {len(datos_docentes)} docentes cargados")
        return True
    except Exception as e:
        messagebox.showerror("Error Excel", str(e)); return False

# ============ AGREGAR UN ALUMNO ============
def agregar_un_alumno(nombre, grado, numero_lista):
    nombre = nombre.strip(); grado = grado.strip()
    if not nombre or not grado:
        messagebox.showwarning("Falta dato", "Escribe nombre y grado"); return False
    try:
        con = conectar(); cur = con.cursor()
        cur.execute("SELECT id FROM grados WHERE nombre=%s", (grado,))
        r = cur.fetchone()
        if r: gid = r[0]
        else:
            cur.execute("INSERT INTO grados (nombre, total_alumnos) VALUES (%s,0)", (grado,))
            gid = cur.lastrowid
        if numero_lista == 0 or numero_lista == "":
            cur.execute("SELECT COALESCE(MAX(numero_lista),0)+1 FROM alumnos WHERE grado_id=%s", (gid,))
            numero_lista = cur.fetchone()[0]
        else:
            numero_lista = int(numero_lista)
            cur.execute("SELECT id FROM alumnos WHERE grado_id=%s AND numero_lista=%s", (gid, numero_lista))
            if cur.fetchone():
                messagebox.showerror("Duplicado", f"Ya existe el número {numero_lista} en {grado}")
                con.close(); return False
        cur.execute("INSERT INTO alumnos (grado_id, numero_lista, nombre_completo) VALUES (%s,%s,%s)", (gid, numero_lista, nombre))
        cur.execute("UPDATE grados SET total_alumnos=(SELECT COUNT(*) FROM alumnos WHERE grado_id=%s) WHERE id=%s", (gid, gid))
        con.commit(); con.close()
        cargar_datos_db()
        messagebox.showinfo("Guardado", f"Alumno {nombre} agregado a {grado} con número {numero_lista}. Ya le aparece al docente.")
        return True
    except Exception as e:
        messagebox.showerror("Error DB", str(e)); return False

# ============ AGREGAR UN DOCENTE - NUEVO ============
def agregar_un_docente(nombre, usuario, password, grupo):
    nombre = nombre.strip(); usuario = usuario.strip().lower(); password = password.strip(); grupo = grupo.strip()
    if not nombre or not usuario or not password:
        messagebox.showwarning("Falta dato", "Escribe nombre, usuario y contraseña"); return False
    try:
        con = conectar(); cur = con.cursor()
        cur.execute("SELECT id FROM usuarios WHERE usuario=%s", (usuario,))
        if cur.fetchone():
            messagebox.showerror("Ya existe", f"El usuario '{usuario}' ya existe. Elige otro.")
            con.close(); return False
        cur.execute("INSERT INTO usuarios (nombre, usuario, password, rol, grupo_asignado, estado) VALUES (%s,%s,%s,'docente',%s,'aprobado')", (nombre, usuario, password, grupo))
        con.commit(); con.close()
        messagebox.showinfo("Guardado", f"Docente {nombre} agregado con usuario {usuario}. Ya puede iniciar sesión.")
        return True
    except Exception as e:
        messagebox.showerror("Error DB", str(e)); return False

# ============ DICCIONARIO BILINGÜE ============
CARPETA_DICCIONARIO = "diccionarios"
def asegurar_carpeta_diccionario():
    if not os.path.exists(CARPETA_DICCIONARIO):
        os.makedirs(CARPETA_DICCIONARIO)
def listar_pdfs_diccionario():
    asegurar_carpeta_diccionario()
    archivos = []
    for f in os.listdir(CARPETA_DICCIONARIO):
        if f.lower().endswith(".pdf"):
            ruta = os.path.join(CARPETA_DICCIONARIO, f)
            tam = os.path.getsize(ruta) // 1024
            archivos.append((f, ruta, f"{tam} KB"))
    return archivos
def vista_diccionario(parent):
    asegurar_carpeta_diccionario()
    tk.Label(parent, text="📖 Diccionario Bilingüe", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
    tk.Label(parent, text="Español - Inglés  •  El diccionario se sube como PDF", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,10))
    if USUARIO_ACTUAL.get("rol") == "director":
        card = tk.Frame(parent, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=20, pady=15)
        card.pack(fill="x", padx=25, pady=10)
        tk.Label(card, text="Subir Diccionario en PDF:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        tk.Label(card, text="Elige el PDF de tu computadora y se guardará en el programa para que los docentes lo abran.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 10)).pack(anchor="w", pady=5)
        lbl_archivo = tk.Label(card, text="Ningún archivo seleccionado", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 10)); lbl_archivo.pack(anchor="w", pady=5)
        ruta_var = {"ruta": ""}
        def elegir():
            ruta = filedialog.askopenfilename(title="Selecciona el Diccionario en PDF", filetypes=[("PDF", "*.pdf"), ("Todos", "*.*")])
            if ruta:
                ruta_var["ruta"] = ruta
                lbl_archivo.config(text=f"Archivo: {os.path.basename(ruta)}")
        def subir():
            if not ruta_var["ruta"]:
                messagebox.showwarning("Falta archivo", "Primero elige un PDF"); return
            try:
                nombre = os.path.basename(ruta_var["ruta"])
                destino = os.path.join(CARPETA_DICCIONARIO, nombre)
                shutil.copy2(ruta_var["ruta"], destino)
                messagebox.showinfo("Listo", f"Diccionario '{nombre}' subido correctamente.\nYa lo pueden ver los docentes.")
                ruta_var["ruta"] = ""
                lbl_archivo.config(text="Ningún archivo seleccionado")
                cargar_lista()
            except Exception as e:
                messagebox.showerror("Error", str(e))
        f_btn = tk.Frame(card, bg=BLANCO); f_btn.pack(fill="x", pady=5)
        tk.Button(f_btn, text="📂 ELEGIR PDF", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=elegir).pack(side="left", fill="x", expand=True, padx=(0,5))
        tk.Button(f_btn, text="⬆️ SUBIR DICCIONARIO", bg="#611232", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=subir).pack(side="left", fill="x", expand=True, padx=(5,0))
    tk.Label(parent, text="Diccionarios disponibles:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=25, pady=(10,5))
    tree = ttk.Treeview(parent, columns=("Nombre", "Tamaño"), show="headings", height=8)
    tree.heading("Nombre", text="Nombre del PDF"); tree.heading("Tamaño", text="Tamaño")
    tree.column("Nombre", width=500); tree.column("Tamaño", width=120)
    tree.pack(fill="both", expand=True, padx=25, pady=5)
    def cargar_lista():
        for i in tree.get_children(): tree.delete(i)
        pdfs = listar_pdfs_diccionario()
        if not pdfs:
            tree.insert("", "end", values=("Aún no hay ningún diccionario subido. El director debe subir el PDF.", ""))
        else:
            for nombre, ruta, tam in pdfs:
                tree.insert("", "end", values=(nombre, tam), tags=(ruta,))
        return pdfs
    def abrir_pdf():
        sel = tree.selection()
        if not sel: messagebox.showwarning("Falta", "Selecciona un diccionario"); return
        vals = tree.item(sel[0])["values"]
        if "Aún no hay" in vals[0]: return
        tags = tree.item(sel[0])["tags"]
        if not tags: return
        ruta = os.path.abspath(tags[0])
        try: webbrowser.open(ruta)
        except Exception as e: messagebox.showerror("Error", f"No se pudo abrir el PDF: {e}")
    def borrar_pdf():
        if USUARIO_ACTUAL.get("rol") != "director": return
        sel = tree.selection()
        if not sel: messagebox.showwarning("Falta", "Selecciona un diccionario para borrar"); return
        vals = tree.item(sel[0])["values"]
        if "Aún no hay" in vals[0]: return
        tags = tree.item(sel[0])["tags"]
        if not tags: return
        if messagebox.askyesno("¿Borrar?", f"¿Borrar el diccionario '{vals[0]}'?"):
            try:
                os.remove(tags[0]); messagebox.showinfo("Listo", "Diccionario borrado"); cargar_lista()
            except Exception as e: messagebox.showerror("Error", str(e))
    btns = tk.Frame(parent, bg=BLANCO); btns.pack(fill="x", padx=25, pady=10)
    tk.Button(btns, text="📖 ABRIR PDF", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=abrir_pdf).pack(side="left", fill="x", expand=True, padx=(0,5))
    tk.Button(btns, text="🔄 ACTUALIZAR LISTA", bg=DORADO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=12, command=cargar_lista).pack(side="left", fill="x", expand=True, padx=5)
    if USUARIO_ACTUAL.get("rol") == "director":
        tk.Button(btns, text="🗑️ BORRAR PDF", bg="#8B0000", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=12, command=borrar_pdf).pack(side="left", fill="x", expand=True, padx=(5,0))
    cargar_lista()

# ============ MOTOR DE ALERTAS ============
def obtener_alertas_activas():
    alertas = []
    try:
        con = conectar(); cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM reportes_alerta ORDER BY fecha DESC LIMIT 20")
        for r in cur.fetchall():
            nivel = r.get('nivel_riesgo','Medio')
            if nivel == 'Alto':
                color, campana, titulo = "#B22222", "🔴", "ALERTA ALTA - Conducta grave"
            elif nivel == 'Medio':
                color, campana, titulo = "#C9A86A", "🟡", "ALERTA MEDIA - Conducta / Falta"
            else:
                color, campana, titulo = "#2E7D32", "🟢", "AVISO - Evidencia leve"
            alertas.append({"fecha": str(r['fecha']), "tipo": "Conducta / Reporte", "alumno": r['alumno_nombre'], "grupo": r['grado_grupo'], "docente": r['docente'], "detalle": f"{r['tipo']} | {r['descripcion']} | Acción: {r['accion_propuesta']}", "nivel": nivel, "color": color, "campana": campana, "titulo": titulo})
        cur.execute("SELECT * FROM justificantes ORDER BY fecha_falta DESC LIMIT 10")
        for r in cur.fetchall():
            alertas.append({"fecha": str(r['fecha_falta']), "tipo": "Falta - Justificante", "alumno": r['alumno_nombre'], "grupo": r['grado_grupo'], "docente": r['docente'], "detalle": f"{r['motivo']} | {r['num_dias']} día(s) | Tutor: {r['tutor']} | {r['descripcion']}", "nivel": "Medio", "color": "#C9A86A", "campana": "🟡", "titulo": "FALTA JUSTIFICADA"})
        cur.execute("SELECT a.nombre_completo, g.nombre as grupo, s.fecha FROM asistencia s JOIN alumnos a ON a.id=s.alumno_id JOIN grados g ON g.id=a.grado_id WHERE s.fecha=CURRENT_DATE AND s.estado='Falto' LIMIT 10")
        for r in cur.fetchall():
            alertas.append({"fecha": str(r['fecha']), "tipo": "Falta - Sin justificar", "alumno": r['nombre_completo'], "grupo": r['grupo'], "docente": "Sistema", "detalle": "Faltó hoy y no tiene justificante todavía", "nivel": "Alto", "color": "#B22222", "campana": "🔴", "titulo": "FALTA SIN JUSTIFICAR"})
        con.close()
    except Exception as e:
        print("Error alertas:", e)
    return alertas

def vista_motor_alertas(parent):
    tk.Label(parent, text="🔔 Motor de Alertas - A base de Conductas", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
    tk.Label(parent, text="Campanas de colores  •  🔴 Alto  •  🟡 Medio  •  🟢 Bajo / Evidencia", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,10))
    alertas = obtener_alertas_activas()
    rojas = sum(1 for a in alertas if a['nivel']=='Alto')
    amarillas = sum(1 for a in alertas if a['nivel']=='Medio')
    verdes = sum(1 for a in alertas if a['nivel']=='Bajo')
    kpi = tk.Frame(parent, bg=BLANCO); kpi.pack(fill="x", padx=25, pady=5)
    for emoji, titulo, num, color in [("🔴","ALERTAS ALTAS",rojas,"#B22222"),("🟡","ALERTAS MEDIAS",amarillas,"#C9A86A"),("🟢","EVIDENCIAS / LEVES",verdes,"#2E7D32"),("🔔","TOTAL ALERTAS",len(alertas),GUINDA)]:
        f = tk.Frame(kpi, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=12, pady=10); f.pack(side="left", expand=True, fill="x", padx=5)
        tk.Frame(f, bg=color, height=4).pack(fill="x")
        tk.Label(f, text=f"{emoji} {titulo}", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(5,0))
        tk.Label(f, text=str(num), bg=BLANCO, fg=color, font=("Segoe UI", 22, "bold")).pack(anchor="w")
    canvas = tk.Canvas(parent, bg=BLANCO, highlightthickness=0)
    scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
    scroll = tk.Frame(canvas, bg=BLANCO)
    scroll.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    win = canvas.create_window((0,0), window=scroll, anchor="nw")
    canvas.bind("<Configure>", lambda e: canvas.itemconfig(win, width=e.width))
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True, padx=25, pady=10); scrollbar.pack(side="right", fill="y")
    if not alertas:
        tk.Label(scroll, text="✅ Sin alertas por ahora. Todo en orden.", bg=BLANCO, fg="#2E7D32", font=("Segoe UI", 14, "bold")).pack(pady=30)
    for a in alertas:
        card = tk.Frame(scroll, bg=BEIGE_CLARO, highlightbackground=a['color'], highlightthickness=2, padx=12, pady=10)
        card.pack(fill="x", pady=5)
        tk.Label(card, text=f"{a['campana']} {a['titulo']}  •  {a['fecha']}", bg=BEIGE_CLARO, fg=a['color'], font=("Segoe UI", 11, "bold")).pack(anchor="w")
        tk.Label(card, text=f"Alumno: {a['alumno']}  •  Grupo: {a['grupo']}  •  Docente: {a['docente']}", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(card, text=f"Tipo: {a['tipo']}", bg=BEIGE_CLARO, fg="#8A7A70", font=("Segoe UI", 10)).pack(anchor="w")
        tk.Label(card, text=a['detalle'], bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10), wraplength=800, justify="left").pack(anchor="w", pady=3)
    canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

def vista_dashboard_kpis(parent):
    tk.Label(parent, text="📊 Dashboard - KPIs Generales", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
    tk.Label(parent, text="Datos reales de la base de datos - Hoy", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,10))
    try:
        con = conectar(); cur = con.cursor()
        cur.execute("SELECT COUNT(*) FROM alumnos"); total_alumnos = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Asistio'"); asist = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Falto'"); falt = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Retardo'"); ret = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM reportes_alerta WHERE nivel_riesgo='Alto'"); alto = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM justificantes"); just = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM usuarios WHERE estado='pendiente'"); pendientes = cur.fetchone()[0]
        con.close()
    except: total_alumnos, asist, falt, ret, alto, just, pendientes = 0,0,0,0,0,0,0
    porc_asist = round((asist / total_alumnos * 100),1) if total_alumnos>0 else 0
    kpi = tk.Frame(parent, bg=BLANCO); kpi.pack(fill="x", padx=25, pady=5)
    datos_kpi = [("👨‍🎓 TOTAL ALUMNOS", total_alumnos, GUINDA, "En el sistema"), ("✅ ASISTENCIA HOY", f"{asist}  ({porc_asist}%)", "#2E7D32", "Presentes hoy"), ("❌ FALTAS HOY", falt, "#B22222", "Sin justificar"), ("⏰ RETARDOS", ret, "#C9A86A", "Llegaron tarde"), ("🔴 ALERTAS ALTAS", alto, "#B22222", "Conductas graves"), ("📄 JUSTIFICANTES", just, GUINDA, "Total registrados")]
    for titulo, num, color, sub in datos_kpi:
        f = tk.Frame(kpi, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=12, pady=12); f.pack(side="left", expand=True, fill="x", padx=4)
        tk.Frame(f, bg=color, height=4).pack(fill="x")
        tk.Label(f, text=titulo, bg=BLANCO, fg=GUINDA, font=("Segoe UI", 8, "bold")).pack(anchor="w", pady=(5,0))
        tk.Label(f, text=str(num), bg=BLANCO, fg=color, font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(f, text=sub, bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 8)).pack(anchor="w")
    barra_frame = tk.Frame(parent, bg=BEIGE_CLARO, padx=15, pady=12); barra_frame.pack(fill="x", padx=25, pady=15)
    tk.Label(barra_frame, text=f"📈 Asistencia hoy: {porc_asist}%  •  {asist} de {total_alumnos} alumnos", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
    barra_bg = tk.Frame(barra_frame, bg="white", height=22); barra_bg.pack(fill="x", pady=8)
    if total_alumnos>0:
        tk.Frame(barra_bg, bg="#2E7D32", width=int(600 * porc_asist/100)).pack(side="left", fill="y")
    if USUARIO_ACTUAL.get("rol")=="director" and pendientes>0:
        tk.Label(parent, text=f"⚠ Tienes {pendientes} cuenta(s) pendiente(s) de aprobar. Ve a '✅ Aprobar Cuentas' en el menú.", bg="#FFE0E0", fg="#8B0000", font=("Segoe UI", 11, "bold"), padx=12, pady=8).pack(fill="x", padx=25, pady=5)
    tk.Label(parent, text="Tip: Usa el menú de la izquierda en '🔔 Motor de Alertas' para ver el detalle de cada campana.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 9)).pack(anchor="w", padx=25)

# ============ CONTRASEÑAS - SOLO DIRECTOR ============
def vista_gestionar_contrasenas(parent):
    tk.Label(parent, text="🔐 Administrar contraseñas", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
    tk.Label(parent, text="El Director puede asignar o restablecer la contraseña de cada docente.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,15))
    card = tk.Frame(parent, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=20, pady=20)
    card.pack(fill="x", padx=25, pady=10)
    tk.Label(card, text="Selecciona al docente:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
    usuario_var = tk.StringVar()
    combo = ttk.Combobox(card, textvariable=usuario_var, state="readonly", font=("Segoe UI", 11))
    combo.pack(fill="x", ipady=5, pady=7)
    tk.Label(card, text="Nueva contraseña:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
    entry_nueva = tk.Entry(card, font=("Segoe UI", 12), show="•")
    entry_nueva.pack(fill="x", ipady=7, pady=6)
    tk.Label(card, text="Confirmar nueva contraseña:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
    entry_confirmar = tk.Entry(card, font=("Segoe UI", 12), show="•")
    entry_confirmar.pack(fill="x", ipady=7, pady=6)
    lbl_estado = tk.Label(card, text="", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 10, "bold"))
    lbl_estado.pack(anchor="w", pady=5)
    usuarios = {}
    def cargar_docentes():
        try:
            con = conectar()
            cur = con.cursor(dictionary=True)
            cur.execute("SELECT id, nombre, usuario FROM usuarios WHERE rol='docente' AND estado='aprobado' ORDER BY nombre")
            rows = cur.fetchall()
            con.close()
            usuarios.clear()
            opciones = []
            for r in rows:
                etiqueta = f"{r['nombre']} ({r['usuario']})"
                usuarios[etiqueta] = r['id']
                opciones.append(etiqueta)
            combo["values"] = opciones
            usuario_var.set(opciones[0] if opciones else "")
            if not opciones:
                lbl_estado.config(text="No hay docentes aprobados registrados.")
        except Exception as e:
            lbl_estado.config(text=f"Error al cargar docentes: {e}")
    def guardar_nueva():
        seleccionado = usuario_var.get()
        nueva = entry_nueva.get().strip()
        confirmar = entry_confirmar.get().strip()
        if not seleccionado or seleccionado not in usuarios:
            messagebox.showwarning("Falta seleccionar", "Selecciona un docente.")
            return
        if len(nueva) < 4:
            messagebox.showwarning("Contraseña corta", "La contraseña debe tener mínimo 4 caracteres.")
            return
        if nueva != confirmar:
            messagebox.showwarning("No coincide", "Las contraseñas no coinciden.")
            return
        if not messagebox.askyesno("Confirmar cambio", f"¿Asignar esta nueva contraseña a {seleccionado}?"):
            return
        try:
            con = conectar()
            cur = con.cursor()
            cur.execute("UPDATE usuarios SET password=%s WHERE id=%s AND rol='docente'", (nueva, usuarios[seleccionado]))
            con.commit()
            actualizado = cur.rowcount
            con.close()
            if actualizado:
                messagebox.showinfo("Contraseña actualizada", f"La nueva contraseña de {seleccionado} quedó registrada.")
                entry_nueva.delete(0, "end")
                entry_confirmar.delete(0, "end")
                lbl_estado.config(text="Contraseña actualizada correctamente.")
            else:
                messagebox.showerror("Sin cambios", "No se pudo actualizar la contraseña.")
        except Exception as e:
            messagebox.showerror("Error de base de datos", str(e))
    tk.Button(card, text="🔄 REGISTRAR NUEVA CONTRASEÑA", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=guardar_nueva).pack(fill="x", pady=(12,5))
    tk.Button(card, text="↻ ACTUALIZAR LISTA DE DOCENTES", bg=DORADO, fg=GUINDA, font=("Segoe UI", 10, "bold"), bd=0, pady=9, command=cargar_docentes).pack(fill="x")
    tk.Label(card, text="Por seguridad, comparte la nueva contraseña directamente con el docente.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 9)).pack(anchor="w", pady=(12,0))
    cargar_docentes()

# ============ APROBAR CUENTAS ============
def vista_aprobar_cuentas(parent):
    tk.Label(parent, text="✅ Aprobar Cuentas Nuevas", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
    tk.Label(parent, text="Aquí el director aprueba o rechaza a los docentes que se registraron desde el Login", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,10))
    lbl_total = tk.Label(parent, text="", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")); lbl_total.pack(anchor="w", padx=25, pady=5)
    cols = ("Nombre","Usuario","Rol","Grupo","Estado")
    tree = ttk.Treeview(parent, columns=cols, show="headings", height=12)
    for c in cols: tree.heading(c, text=c)
    tree.column("Nombre", width=220); tree.column("Usuario", width=150); tree.column("Rol", width=110); tree.column("Grupo", width=160); tree.column("Estado", width=120)
    tree.pack(fill="both", expand=True, padx=25, pady=10)
    def cargar():
        for i in tree.get_children(): tree.delete(i)
        try:
            con = conectar(); cur = con.cursor(dictionary=True)
            cur.execute("SELECT * FROM usuarios WHERE estado='pendiente' AND rol='docente' ORDER BY id DESC")
            rows = cur.fetchall(); con.close()
            for r in rows:
                tree.insert("", "end", values=(r['nombre'], r['usuario'], r['rol'], r.get('grupo_asignado') or "", r['estado']), tags=(r['id'],))
            lbl_total.config(text=f"Pendientes de aprobar: {len(rows)}")
            if not rows:
                tree.insert("", "end", values=("No hay cuentas pendientes. Todo aprobado ✅", "", "", "", ""))
        except Exception as e: lbl_total.config(text=f"Error: {e}")
    def cambiar_estado(nuevo_estado):
        sel = tree.selection()
        if not sel: messagebox.showwarning("Falta", "Selecciona una cuenta"); return
        vals = tree.item(sel[0])["values"]
        if "No hay cuentas" in vals[0]: return
        tags = tree.item(sel[0])["tags"]
        if not tags: return
        uid = tags[0]
        if nuevo_estado=="aprobado":
            if not messagebox.askyesno("¿Aprobar?", f"¿Aprobar la cuenta de {vals[0]} ({vals[1]})?\nYa podrá entrar al sistema."): return
        else:
            if not messagebox.askyesno("¿Rechazar?", f"¿Rechazar y borrar la cuenta de {vals[0]} ({vals[1]})?"): return
        try:
            con = conectar(); cur = con.cursor()
            if nuevo_estado == "aprobado":
                cur.execute("UPDATE usuarios SET estado='aprobado' WHERE id=%s AND rol='docente' AND estado='pendiente'", (uid,))
                if cur.rowcount:
                    messagebox.showinfo("Aprobado", f"Cuenta de {vals[0]} aprobada. Ya puede iniciar sesión.")
                else:
                    messagebox.showwarning("Sin cambios", "La cuenta ya no está pendiente.")
            else:
                cur.execute("UPDATE usuarios SET estado='rechazado' WHERE id=%s AND rol='docente' AND estado='pendiente'", (uid,))
                if cur.rowcount:
                    messagebox.showinfo("Rechazado", f"La cuenta de {vals[0]} fue rechazada.")
                else:
                    messagebox.showwarning("Sin cambios", "La cuenta ya no está pendiente.")
            con.commit(); con.close(); cargar()
        except Exception as e: messagebox.showerror("Error", str(e))
    btns = tk.Frame(parent, bg=BLANCO); btns.pack(fill="x", padx=25, pady=10)
    tk.Button(btns, text="✅ APROBAR CUENTA", bg="#2E7D32", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=lambda: cambiar_estado("aprobado")).pack(side="left", fill="x", expand=True, padx=(0,5))
    tk.Button(btns, text="❌ RECHAZAR CUENTA", bg="#B22222", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=lambda: cambiar_estado("rechazado")).pack(side="left", fill="x", expand=True, padx=5)
    tk.Button(btns, text="🔄 ACTUALIZAR", bg=DORADO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=12, command=cargar).pack(side="left", fill="x", expand=True, padx=(5,0))
    cargar()

GUINDA = "#4E0F27"; DORADO = "#C9A86A"; BEIGE = "#F5E6D3"; BLANCO = "#FDF8F0"; BEIGE_CLARO = "#F5F0E6"; BORDER = "#D9C5A0"
GRADOS = cargar_datos_db()
GRADO_ACTUAL = None; ESTADOS = {}; ESTADOS_INC = {}
USUARIO_ACTUAL = {"nombre": "", "usuario": "", "rol": "", "grupo": ""}

class AutocompleteEntry(tk.Entry):
    def __init__(self, master, lista_nombres=[], **kw):
        super().__init__(master, **kw)
        self.lista = lista_nombres; self.listbox = None
        self.bind("<KeyRelease>", self._filtrar)
    def _filtrar(self, e):
        if e.keysym in ("Up","Down","Return"): return
        texto=self.get().lower()
        if self.listbox:
            try: self.listbox.destroy()
            except: pass
            self.listbox=None
        if len(texto)<2: return
        matches=[n for n in self.lista if texto in n.lower()]
        if not matches: return
        self.listbox=tk.Listbox(self.master, bg=BLANCO, fg=GUINDA, relief="solid", bd=1, height=min(5,len(matches)), font=("Arial",11))
        self.listbox.place(x=self.winfo_x(), y=self.winfo_y()+self.winfo_height(), width=self.winfo_width())
        for m in matches: self.listbox.insert("end", m)
        self.listbox.bind("<<ListboxSelect>>", self._elegir)
        self.listbox.lift()
    def _elegir(self, e):
        if self.listbox and self.listbox.curselection():
            self.delete(0,"end"); self.insert(0, self.listbox.get(self.listbox.curselection()))
            self.listbox.destroy(); self.listbox=None

def limpiar():
    for w in ventana.winfo_children(): w.destroy()

def cerrar_sesion():
    USUARIO_ACTUAL["nombre"] = ""
    USUARIO_ACTUAL["usuario"] = ""
    USUARIO_ACTUAL["rol"] = ""
    USUARIO_ACTUAL["grupo"] = ""
    pantalla_login()

def crear_header_login():
    header = tk.Frame(ventana, bg="#611232", height=55)
    header.pack(fill="x"); header.pack_propagate(False)
    tk.Label(header, text="PRIMARIA NEZAHUALCÓYOTL", font=("Segoe UI", 12, "bold"), bg="#611232", fg="white").pack(side="left", padx=20, pady=10)
    tk.Label(header, text="Alerta Temprana", font=("Segoe UI", 9), bg="#611232", fg=DORADO).pack(side="right", padx=20)
    tk.Frame(ventana, bg=DORADO, height=2).pack(fill="x")

def login():
    u_raw = entrada_user.get().strip().lower()
    if u_raw == "escribe tu usuario...":
        u_raw = ""
    if not u_raw or not entrada_pass.get():
        messagebox.showwarning("Aviso", "Escribe usuario y contraseña"); return
    u = u_raw; p = entrada_pass.get().strip()
    try:
        con = conectar(); cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM usuarios WHERE usuario=%s AND password=%s", (u, p))
        user = cur.fetchone(); con.close()
    except Exception as e:
        messagebox.showerror("Error DB", f"No conecta a XAMPP: {e}"); return
    if user:
        estado = (user.get('estado') or 'aprobado').strip().lower()
        if estado == 'pendiente':
            messagebox.showwarning("Cuenta pendiente", f"Hola {user.get('nombre')}, tu cuenta todavía está pendiente de aprobación.\n\nEl director debe aprobarla antes de que puedas iniciar sesión.")
            return
        if estado != 'aprobado':
            messagebox.showerror("Cuenta no autorizada", "Esta cuenta fue rechazada o está desactivada. Comunícate con el director.")
            return
        rol = (user.get('rol') or '').strip().lower()
        if rol not in ('director', 'docente'):
            messagebox.showerror("Rol no válido", "La cuenta no tiene un tipo de usuario autorizado.")
            return
        USUARIO_ACTUAL["nombre"] = user.get('nombre', user['usuario'])
        USUARIO_ACTUAL["usuario"] = user['usuario']
        USUARIO_ACTUAL["rol"] = rol
        USUARIO_ACTUAL["grupo"] = user.get('grupo_asignado') or ""
        if rol == "director":
            vista_directivo()
        else:
            vista_docente()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrecta")

def pantalla_crear_cuenta():
    limpiar(); crear_header_login()
    fondo = tk.Frame(ventana, bg=BEIGE); fondo.pack(expand=True, fill="both")
    canvas = tk.Canvas(fondo, bg=BEIGE, highlightthickness=0)
    scrollbar = tk.Scrollbar(fondo, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg=BEIGE)
    scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    win_id = canvas.create_window((0,0), window=scroll_frame, anchor="n")
    canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
    card = tk.Frame(scroll_frame, bg=BLANCO, highlightbackground=DORADO, highlightthickness=1, padx=35, pady=25)
    card.pack(padx=20, pady=20)
    tk.Label(card, text="REGISTRO DE DOCENTES", font=("Segoe UI", 14, "bold"), bg=BLANCO, fg="#611232").pack(pady=(0,5))
    tk.Label(card, text="La cuenta quedará PENDIENTE hasta que el Director la apruebe", font=("Segoe UI", 9), bg=BLANCO, fg="#B22222").pack(pady=(0,15))
    def campo(texto):
        tk.Label(card, text=texto, bg=BLANCO, font=("Segoe UI", 11), anchor="w").pack(fill="x")
        e = tk.Entry(card, font=("Segoe UI", 11), bg="#FFFBF5", bd=0, highlightthickness=1, highlightbackground="#D9C5A0")
        e.pack(fill="x", ipady=10, pady=5); return e
    e_nombre = campo("Nombre completo:")
    e_usuario = campo("Usuario (ej: ana.1a):")
    e_pass = campo("Contraseña:"); e_pass.config(show="•")
    e_pass2 = campo("Confirmar contraseña:"); e_pass2.config(show="•")
    tk.Label(card, text="Grupo asignado:", bg=BLANCO, font=("Segoe UI", 11), anchor="w").pack(fill="x")
    grupo_var = tk.StringVar(value="1° Primaria")
    ttk.Combobox(card, textvariable=grupo_var, values=["1° Primaria","2° Primaria","3° Primaria","4° Primaria","5° Primaria","6° Primaria"], state="readonly", font=("Segoe UI", 11)).pack(fill="x", ipady=4, pady=5)
    def registrar():
        nombre = e_nombre.get().strip(); usuario = e_usuario.get().strip().lower()
        pw = e_pass.get().strip(); pw2 = e_pass2.get().strip()
        if not nombre or not usuario or not pw:
            messagebox.showwarning("Falta dato", "Llena nombre, usuario y contraseña"); return
        if len(pw) < 4:
            messagebox.showwarning("Contraseña corta", "La contraseña debe tener mínimo 4 caracteres"); return
        if pw != pw2:
            messagebox.showwarning("No coincide", "Las contraseñas no coinciden"); return
        try:
            con = conectar(); cur = con.cursor()
            cur.execute("SELECT id FROM usuarios WHERE usuario=%s", (usuario,))
            if cur.fetchone():
                con.close(); messagebox.showerror("Ya existe", f"El usuario '{usuario}' ya existe. Elige otro."); return
            cur.execute("INSERT INTO usuarios (nombre, usuario, password, rol, grupo_asignado, estado) VALUES (%s,%s,%s,%s,%s,%s)", (nombre, usuario, pw, "docente", grupo_var.get(), "pendiente"))
            con.commit(); con.close()
            messagebox.showinfo("Registro completado", "Tu cuenta de docente quedó PENDIENTE. El Director debe aprobarla antes de que puedas iniciar sesión.")
            pantalla_login()
        except Exception as e:
            messagebox.showerror("Error DB", str(e))
    tk.Button(card, text="REGISTRARME COMO DOCENTE", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, cursor="hand2", command=registrar).pack(fill="x", pady=12)
    tk.Button(card, text="← Volver al Login", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10, "bold"), bd=0, pady=10, cursor="hand2", command=pantalla_login).pack(fill="x")
    canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

def pantalla_login():
    limpiar(); crear_header_login()
    main = tk.Frame(ventana, bg=BEIGE); main.pack(expand=True, fill="both")
    izq = tk.Frame(main, bg="#611232", width=450); izq.pack(side="left", fill="y"); izq.pack_propagate(False)
    tk.Label(izq, text="🏫", bg="#611232", fg="white", font=("Segoe UI", 70)).pack(pady=(60,5))
    tk.Label(izq, text="PRIMARIA", bg="#611232", fg="white", font=("Segoe UI", 28, "bold")).pack()
    tk.Label(izq, text="NEZAHUALCÓYOTL", bg="#611232", fg=DORADO, font=("Segoe UI", 28, "bold")).pack()
    tk.Frame(izq, bg=DORADO, height=4, width=80).pack(pady=15)
    tk.Label(izq, text="Alerta Temprana", bg="#611232", fg="white", font=("Segoe UI", 16)).pack()
    tk.Label(izq, text="Detecta a tiempo.\nActúa a tiempo.", bg="#611232", fg="#EADDC8", font=("Segoe UI", 11), justify="center").pack(pady=15)
    for emoji, titulo, sub in [("✅","Asistencia","Control diario"),("⚠","Alertas","Conductas y faltas"),("📖","Diccionario","Bilingüe en PDF")]:
        f = tk.Frame(izq, bg="#7A1A3A", padx=15, pady=10); f.pack(fill="x", padx=30, pady=5)
        tk.Label(f, text=f"{emoji}  {titulo}", bg="#7A1A3A", fg="white", font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x")
        tk.Label(f, text=sub, bg="#7A1A3A", fg="#EADDC8", font=("Segoe UI", 9), anchor="w").pack(fill="x")
    tk.Label(izq, text="Ciclo 2025 - 2026", bg="#611232", fg=DORADO, font=("Segoe UI", 9, "bold")).pack(side="bottom", pady=20)
    der = tk.Frame(main, bg=BEIGE); der.pack(side="right", fill="both", expand=True)
    canvas = tk.Canvas(der, bg=BEIGE, highlightthickness=0)
    scrollbar = tk.Scrollbar(der, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg=BEIGE)
    scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    win_id = canvas.create_window((0,0), window=scroll_frame, anchor="n")
    canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
    sombra = tk.Frame(scroll_frame, bg="#E5DCCB", padx=2, pady=2); sombra.pack(padx=20, pady=20)
    card = tk.Frame(sombra, bg=BLANCO, highlightbackground=DORADO, highlightthickness=2, padx=35, pady=25)
    card.pack(fill="both", expand=True)
    tk.Label(card, text="👋 ¡Bienvenido!", bg=BLANCO, fg="#611232", font=("Segoe UI", 18, "bold")).pack()
    tk.Label(card, text="INICIAR SESIÓN", font=("Segoe UI", 11, "bold"), bg=BLANCO, fg="#8A7A70").pack(pady=(0,15))
    tk.Label(card, text="👤  Usuario:", bg=BLANCO, font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x")
    global entrada_user, entrada_pass
    entrada_user = tk.Entry(card, font=("Segoe UI", 12), bg="#FFFBF5", bd=0, highlightthickness=2, highlightbackground="#D9C5A0", highlightcolor="#611232", width=38)
    entrada_user.pack(fill="x", ipady=11, pady=5)
    entrada_user.insert(0, "Escribe tu usuario...")
    entrada_user.config(fg="#AAAAAA")
    def limpiar_usuario(e):
        if entrada_user.get() == "Escribe tu usuario...":
            entrada_user.delete(0, "end"); entrada_user.config(fg=GUINDA)
    entrada_user.bind("<FocusIn>", limpiar_usuario)
    tk.Label(card, text="🔒  Contraseña:", bg=BLANCO, font=("Segoe UI", 11, "bold"), anchor="w").pack(fill="x")
    fila_pass = tk.Frame(card, bg=BLANCO); fila_pass.pack(fill="x", pady=5)
    entrada_pass = tk.Entry(fila_pass, font=("Segoe UI", 12), show="•", bg="#FFFBF5", bd=0, highlightthickness=2, highlightbackground="#D9C5A0", highlightcolor="#611232")
    entrada_pass.pack(side="left", fill="x", expand=True, ipady=11)
    ver_var = tk.BooleanVar(value=False)
    def ver_pass():
        ver_var.set(not ver_var.get())
        entrada_pass.config(show="" if ver_var.get() else "•")
        btn_ojo.config(text="🙈" if ver_var.get() else "👁️")
    btn_ojo = tk.Button(fila_pass, text="👁️", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 12), bd=0, padx=10, cursor="hand2", command=ver_pass)
    btn_ojo.pack(side="right", padx=(5,0), ipady=5)
    def entrar_hover(e): btn_entrar.config(bg="#8B1A4A")
    def salir_hover(e): btn_entrar.config(bg="#611232")
    btn_entrar = tk.Button(card, text="ENTRAR  →", bg="#611232", fg="white", font=("Segoe UI", 13, "bold"), bd=0, pady=13, cursor="hand2", command=login)
    btn_entrar.pack(fill="x", pady=12)
    btn_entrar.bind("<Enter>", entrar_hover); btn_entrar.bind("<Leave>", salir_hover)
    tk.Button(card, text="¿No tienes cuenta? Crear cuenta", bg=BLANCO, fg="#611232", font=("Segoe UI", 10, "bold", "underline"), bd=0, cursor="hand2", command=pantalla_crear_cuenta).pack(fill="x", pady=5)
    tk.Frame(card, bg="#EADDC8", height=1).pack(fill="x", pady=10)
    tk.Label(card, text="Primaria Nezahualcóyotl  •  Alerta Temprana", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 8)).pack(pady=(12,0))
    entrada_pass.bind("<Return>", lambda e: login())
    canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

def vista_docente():
    limpiar()
    global GRADO_ACTUAL, ESTADOS, ESTADOS_INC
    grupo_inicial = USUARIO_ACTUAL["grupo"] if USUARIO_ACTUAL["grupo"] in GRADOS else "1° Primaria"
    GRADO_ACTUAL = tk.StringVar(value=grupo_inicial)
    ESTADOS = {}; ESTADOS_INC = {}
    for g in GRADOS:
        ESTADOS[g] = {a: tk.StringVar(value="Asistio") for a in GRADOS[g]}
        ESTADOS_INC[g] = {a: tk.BooleanVar(value=False) for a in GRADOS[g]}
    menu = tk.Frame(ventana, bg=GUINDA, width=290); menu.pack(side="left", fill="y"); menu.pack_propagate(False)
    tk.Label(menu, text="DOCENTE\nPANEL", bg=GUINDA, fg=BLANCO, font=("Segoe UI", 18, "bold"), justify="left").pack(anchor="w", padx=20, pady=20)
    tk.Frame(menu, bg=DORADO, height=3, width=60).pack(anchor="w", padx=20, pady=5)
    tk.Label(menu, text=f"{USUARIO_ACTUAL['nombre']}\n{USUARIO_ACTUAL['grupo']}", bg=GUINDA, fg=DORADO, font=("Segoe UI", 10, "bold"), anchor="w", justify="left").pack(anchor="w", padx=20, pady=(5,0))
    contenido = tk.Frame(ventana, bg=BLANCO); contenido.pack(side="right", fill="both", expand=True)

    def crear_vista_justificante(parent):
        nombres = cargar_nombres_alumnos()
        grado_var = tk.StringVar(value=USUARIO_ACTUAL["grupo"] or "3° A"); docente_var = tk.StringVar(value=USUARIO_ACTUAL['nombre'])
        fecha_var = tk.StringVar(value=datetime.now().strftime("%d/%m/%Y")); motivo_var = tk.StringVar(value="Enfermedad")
        faltas_var = tk.StringVar(value="1"); tutor_var = tk.StringVar(); telefono_var = tk.StringVar()
        canvas = tk.Canvas(parent, bg="#EDE6D9", highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#EDE6D9")
        cw = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(cw, width=e.width))
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.configure(yscrollcommand=scrollbar.set); canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
        contenedor = tk.Frame(scrollable_frame, bg="#FFF9F0", highlightbackground=BORDER, highlightthickness=1)
        contenedor.pack(fill="both", expand=True, padx=30, pady=20)
        tk.Label(contenedor, text="FORMATO DE JUSTIFICANTE", font=("Arial", 16, "bold"), bg="#FFF9F0", fg="#611232").pack(pady=12)
        f1 = tk.LabelFrame(contenedor, text=" Datos del alumno ", font=("Arial", 12, "bold"), bg=BLANCO, fg="#611232", padx=15, pady=10, bd=0, highlightbackground=BORDER, highlightthickness=1)
        f1.pack(fill="x", padx=15, pady=8); f1.columnconfigure(1, weight=1)
        tk.Label(f1, text="Nombre del alumno:", bg=BLANCO, font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=8)
        entry_alumno = AutocompleteEntry(f1, nombres, font=("Arial", 12))
        entry_alumno.grid(row=0, column=1, sticky="ew", padx=10, ipady=8)
        tk.Label(f1, text="Grado y grupo:", bg=BLANCO, font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=8)
        ttk.Combobox(f1, textvariable=grado_var, values=["1° A","1° B","2° A","2° B","3° A","3° B","4° A","4° B","5° A","5° B","6° A","6° B"], font=("Arial", 12), state="readonly").grid(row=1, column=1, sticky="ew", padx=10)
        tk.Label(f1, text="Docente:", bg=BLANCO, font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=8)
        tk.Entry(f1, textvariable=docente_var, font=("Arial", 12), state="disabled", disabledbackground="#FFFBF5", disabledforeground=GUINDA).grid(row=2, column=1, sticky="ew", padx=10, ipady=8)
        f2 = tk.LabelFrame(contenedor, text=" Motivo de la inasistencia ", font=("Arial", 12, "bold"), bg=BLANCO, fg="#611232", padx=15, pady=10, bd=0, highlightbackground=BORDER, highlightthickness=1)
        f2.pack(fill="x", padx=15, pady=8); f2.columnconfigure(1, weight=1)
        tk.Label(f2, text="Fecha de falta:", bg=BLANCO, font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=8)
        tk.Entry(f2, textvariable=fecha_var, font=("Arial", 12), width=18).grid(row=0, column=1, sticky="w", padx=10, ipady=6)
        tk.Label(f2, text="No. de días:", bg=BLANCO, font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=8)
        tk.Spinbox(f2, from_=1, to=30, textvariable=faltas_var, font=("Arial", 12), width=10).grid(row=1, column=1, sticky="w", padx=10)
        tk.Label(f2, text="Motivo:", bg=BLANCO, font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=8)
        ttk.Combobox(f2, textvariable=motivo_var, values=["Enfermedad","Cita médica","Asunto familiar","Trámite","Otro"], font=("Arial", 12), state="readonly").grid(row=2, column=1, sticky="ew", padx=10)
        tk.Label(f2, text="Descripción:", bg=BLANCO, font=("Arial", 12)).grid(row=3, column=0, sticky="nw", pady=8)
        descripcion = tk.Text(f2, height=4, font=("Arial", 12)); descripcion.grid(row=3, column=1, sticky="ew", padx=10)
        f3 = tk.LabelFrame(contenedor, text=" Datos del tutor ", font=("Arial", 12, "bold"), bg=BLANCO, fg="#611232", padx=15, pady=10, bd=0, highlightbackground=BORDER, highlightthickness=1)
        f3.pack(fill="x", padx=15, pady=8); f3.columnconfigure(1, weight=1)
        tk.Label(f3, text="Nombre del tutor:", bg=BLANCO, font=("Arial", 12)).grid(row=0, column=0, sticky="w", pady=8)
        tk.Entry(f3, textvariable=tutor_var, font=("Arial", 12)).grid(row=0, column=1, sticky="ew", padx=10, ipady=8)
        tk.Label(f3, text="Teléfono:", bg=BLANCO, font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=8)
        def solo_numero(P): return P.isdigit() or P == ""
        vcmd = ventana.register(solo_numero)
        tk.Entry(f3, textvariable=telefono_var, font=("Arial", 12), validate="key", validatecommand=(vcmd, '%P')).grid(row=1, column=1, sticky="ew", padx=10, ipady=8)
        def limpiar_j():
            entry_alumno.delete(0,"end"); tutor_var.set(""); telefono_var.set(""); descripcion.delete("1.0", "end")
            fecha_var.set(datetime.now().strftime("%d/%m/%Y")); faltas_var.set("1"); motivo_var.set("Enfermedad")
        def generar():
            alumno = entry_alumno.get()
            if not alumno.strip(): messagebox.showwarning("Falta dato", "Escribe el nombre del alumno"); return
            if not tutor_var.get().strip(): messagebox.showwarning("Falta dato", "Escribe el nombre del tutor"); return
            try:
                fecha_db = datetime.strptime(fecha_var.get().strip(), "%d/%m/%Y").date()
                con = conectar(); cur = con.cursor()
                cur.execute("INSERT INTO justificantes (alumno_nombre, grado_grupo, docente, fecha_falta, num_dias, motivo, descripcion, tutor, telefono) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)", (alumno, grado_var.get(), docente_var.get(), fecha_db, int(faltas_var.get()), motivo_var.get(), descripcion.get("1.0","end").strip(), tutor_var.get(), telefono_var.get()))
                con.commit(); con.close()
                messagebox.showinfo("Guardado", "Justificante guardado en la base de datos")
            except Exception as e: messagebox.showerror("Error DB", str(e))
        btns = tk.Frame(contenedor, bg="#FFF9F0"); btns.pack(pady=12)
        tk.Button(btns, text="LIMPIAR", bg=BLANCO, fg="#611232", font=("Arial", 12, "bold"), padx=20, pady=10, command=limpiar_j).pack(side="left", padx=10)
        tk.Button(btns, text="GENERAR JUSTIFICANTE", bg="#611232", fg="white", font=("Arial", 13, "bold"), padx=30, pady=11, command=generar).pack(side="left", padx=10)
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def crear_vista_reportes(parent):
        nombres = cargar_nombres_alumnos()
        grado_var = tk.StringVar(value=USUARIO_ACTUAL["grupo"]); docente_var = tk.StringVar(value=USUARIO_ACTUAL['nombre'])
        fecha_var = tk.StringVar(value=datetime.now().strftime("%d/%m/%Y")); tipo_var = tk.StringVar(value="Inasistencia")
        riesgo_var = tk.StringVar(value="Medio"); apercibimiento_var = tk.BooleanVar(); apoyo_var = tk.BooleanVar()
        canvas = tk.Canvas(parent, bg="#EDE6D9", highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#EDE6D9")
        cw = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(cw, width=e.width))
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.configure(yscrollcommand=scrollbar.set); canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
        contenedor = tk.Frame(scrollable_frame, bg="#FFF8FA", highlightbackground=BORDER, highlightthickness=1)
        contenedor.pack(fill="both", expand=True, padx=30, pady=20)
        f1 = tk.LabelFrame(contenedor, text=" Datos del alumno en riesgo ", font=("Arial", 11, "bold"), bg=BLANCO, fg="#611232", padx=15, pady=10, bd=0, highlightbackground=BORDER, highlightthickness=1)
        f1.pack(fill="x", pady=8, padx=15); f1.columnconfigure(1, weight=1)
        tk.Label(f1, text="Alumno:", bg=BLANCO, font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=6)
        entry_riesgo = AutocompleteEntry(f1, nombres, font=("Arial", 11))
        entry_riesgo.grid(row=0, column=1, sticky="ew", padx=10, pady=4, ipady=7)
        tk.Label(f1, text="Grado y grupo:", bg=BLANCO, font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(f1, textvariable=grado_var, values=["1° A","1° B","2° A","2° B","3° A","3° B","4° A","4° B","5° A","5° B","6° A","6° B"], font=("Arial", 11), state="readonly").grid(row=1, column=1, sticky="ew", padx=10, pady=4)
        tk.Label(f1, text="Docente:", bg=BLANCO, font=("Arial", 11)).grid(row=2, column=0, sticky="w", pady=6)
        tk.Entry(f1, textvariable=docente_var, font=("Arial", 11), state="disabled", disabledbackground="#FFFBF5", disabledforeground=GUINDA).grid(row=2, column=1, sticky="ew", padx=10, pady=4, ipady=7)
        f2 = tk.LabelFrame(contenedor, text=" Detalle de la incidencia ", font=("Arial", 11, "bold"), bg=BLANCO, fg="#611232", padx=15, pady=10, bd=0, highlightbackground=BORDER, highlightthickness=1)
        f2.pack(fill="x", pady=8, padx=15); f2.columnconfigure(1, weight=1)
        tk.Label(f2, text="Fecha:", bg=BLANCO, font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=6)
        tk.Entry(f2, textvariable=fecha_var, font=("Arial", 11), width=18).grid(row=0, column=1, sticky="w", padx=10, pady=4, ipady=6)
        tk.Label(f2, text="Tipo:", bg=BLANCO, font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(f2, textvariable=tipo_var, values=["Inasistencia","Retardo","No entrega tareas","Conducta","Otro"], font=("Arial", 11), state="readonly").grid(row=1, column=1, sticky="ew", padx=10, pady=4)
        tk.Label(f2, text="Nivel de riesgo:", bg=BLANCO, font=("Arial", 11)).grid(row=2, column=0, sticky="w", pady=6)
        riesgo_frame = tk.Frame(f2, bg=BLANCO); riesgo_frame.grid(row=2, column=1, sticky="w", padx=10)
        for r in ["Bajo", "Medio", "Alto"]: tk.Radiobutton(riesgo_frame, text=r, variable=riesgo_var, value=r, bg=BLANCO, font=("Arial", 11)).pack(side="left", padx=10)
        tk.Label(f2, text="Descripción:", bg=BLANCO, font=("Arial", 11)).grid(row=3, column=0, sticky="nw", pady=6)
        descripcion = tk.Text(f2, height=3, font=("Arial", 11)); descripcion.grid(row=3, column=1, sticky="ew", padx=10, pady=4)
        tk.Label(f2, text="Acción propuesta:", bg=BLANCO, font=("Arial", 11)).grid(row=4, column=0, sticky="nw", pady=6)
        accion = tk.Text(f2, height=3, font=("Arial", 11)); accion.grid(row=4, column=1, sticky="ew", padx=10, pady=4)
        f3 = tk.Frame(contenedor, bg=BLANCO, highlightbackground=BORDER, highlightthickness=1); f3.pack(fill="x", pady=10, padx=15)
        tk.Checkbutton(f3, text="Generar Apercibimiento", variable=apercibimiento_var, bg=BLANCO, font=("Arial", 11)).pack(side="left", padx=15, pady=10)
        tk.Checkbutton(f3, text="Generar Plan de recuperación", variable=apoyo_var, bg=BLANCO, font=("Arial", 11)).pack(side="left", padx=15, pady=10)
        def limpiar_r():
            entry_riesgo.delete(0,"end"); grado_var.set(USUARIO_ACTUAL["grupo"]); tipo_var.set("Inasistencia"); riesgo_var.set("Medio")
            fecha_var.set(datetime.now().strftime("%d/%m/%Y")); descripcion.delete("1.0", "end"); accion.delete("1.0", "end")
            apercibimiento_var.set(False); apoyo_var.set(False)
        def generar_r():
            alumno = entry_riesgo.get()
            if not alumno.strip(): messagebox.showwarning("Falta dato", "Escribe el nombre del alumno"); return
            try:
                fecha_db = datetime.strptime(fecha_var.get().strip(), "%d/%m/%Y").date()
                con = conectar(); cur = con.cursor()
                cur.execute("INSERT INTO reportes_alerta (alumno_nombre, grado_grupo, docente, fecha, tipo, nivel_riesgo, descripcion, accion_propuesta, generar_apercibimiento, generar_plan) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (alumno, grado_var.get(), docente_var.get(), fecha_db, tipo_var.get(), riesgo_var.get(), descripcion.get("1.0","end").strip(), accion.get("1.0","end").strip(), int(apercibimiento_var.get()), int(apoyo_var.get())))
                con.commit(); con.close()
                messagebox.showinfo("Guardado", "Reporte guardado en la base de datos")
            except Exception as e: messagebox.showerror("Error DB", str(e))
        botones = tk.Frame(contenedor, bg="#FFF8FA"); botones.pack(pady=18)
        tk.Button(botones, text="GENERAR REPORTE", bg="#611232", fg="white", font=("Arial", 12, "bold"), padx=25, pady=10, bd=0, command=generar_r).pack(side="left", padx=10)
        tk.Button(botones, text="LIMPIAR", bg=BLANCO, fg="#611232", font=("Arial", 11, "bold"), padx=20, pady=10, bd=1, relief="solid", command=limpiar_r).pack(side="left", padx=10)
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def crear_vista_asistencia(parent):
        header = tk.Frame(parent, bg=GUINDA); header.pack(fill="x")
        global titulo_grado, lista_frame
        titulo_grado = tk.Label(header, text=f"  {GRADO_ACTUAL.get()} - Lista Completa", bg=GUINDA, fg=BLANCO, font=("Segoe UI", 13, "bold"), pady=14, padx=15); titulo_grado.pack(side="left")
        tk.Label(header, text=f"{USUARIO_ACTUAL['nombre']} • {USUARIO_ACTUAL['grupo']}", bg=GUINDA, fg=DORADO, font=("Segoe UI", 10, "bold")).pack(side="right", padx=15)
        tk.Frame(parent, bg=DORADO, height=4).pack(fill="x")
        kpi_frame = tk.Frame(parent, bg=BEIGE_CLARO, padx=10, pady=10); kpi_frame.pack(fill="x")
        global l1_num, l2_num, l3_num, l4_num
        def kpi_card(titulo):
            f = tk.Frame(kpi_frame, bg=BLANCO, padx=10, pady=8, highlightbackground=DORADO, highlightthickness=1); f.pack(side="left", padx=5, expand=True, fill="x")
            tk.Label(f, text=titulo, bg=BLANCO, fg=GUINDA, font=("Segoe UI", 8, "bold")).pack(anchor="w")
            lbl = tk.Label(f, text="0", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 18, "bold")); lbl.pack(anchor="w"); return lbl
        l1_num = kpi_card("ASISTIERON"); l2_num = kpi_card("FALTARON"); l3_num = kpi_card("RETARDOS"); l4_num = kpi_card("INCIDENCIAS")
        enc = tk.Frame(parent, bg=BEIGE, padx=10, pady=8); enc.pack(fill="x")
        tk.Label(enc, text="NOMBRE DEL ALUMNO", bg=BEIGE, fg=GUINDA, font=("Segoe UI", 9, "bold"), width=40, anchor="w").pack(side="left")
        canvas_frame = tk.Frame(parent, bg=BLANCO); canvas_frame.pack(fill="both", expand=True)
        global canvas; canvas = tk.Canvas(canvas_frame, bg=BLANCO, highlightthickness=0)
        scroll = tk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview); canvas.configure(yscrollcommand=scroll.set); scroll.pack(side="right", fill="y"); canvas.pack(side="left", fill="both", expand=True)
        global lista_frame; lista_frame = tk.Frame(canvas, bg=BLANCO)
        win_id = canvas.create_window((0,0), window=lista_frame, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
        lista_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units")); cargar_grado()
        def guardar_asistencia():
            g = GRADO_ACTUAL.get(); hoy = datetime.now().date(); hora = datetime.now().strftime("%H:%M:%S")
            try:
                con = conectar(); cur = con.cursor()
                for nombre in GRADOS[g]:
                    aid = GRADO_IDS[g][nombre]
                    estado = ESTADOS[g][nombre].get()
                    inc = 1 if ESTADOS_INC[g][nombre].get() else 0
                    cur.execute("INSERT INTO asistencia (alumno_id, fecha, hora_llegada, estado, tiene_incidencia) VALUES (%s,%s,%s,%s,%s) ON DUPLICATE KEY UPDATE estado=VALUES(estado), hora_llegada=VALUES(hora_llegada), tiene_incidencia=VALUES(tiene_incidencia)", (aid, hoy, hora, estado, inc))
                con.commit(); con.close()
                messagebox.showinfo("Guardado", f"Asistencia de {g} guardada en la base de datos")
            except Exception as e: messagebox.showerror("Error DB", str(e))
        tk.Button(parent, text="GUARDAR ASISTENCIA EN BASE DE DATOS", bg=GUINDA, fg="white", font=("Segoe UI", 11, "bold"), pady=10, command=guardar_asistencia).pack(fill="x", padx=10, pady=10)

    def actualizar_kpi():
        g = GRADO_ACTUAL.get()
        llego = sum(1 for n in GRADOS[g] if ESTADOS[g][n].get() == "Asistio"); falto = sum(1 for n in GRADOS[g] if ESTADOS[g][n].get() == "Falto")
        ret = sum(1 for n in GRADOS[g] if ESTADOS[g][n].get() == "Retardo"); inc = sum(1 for n in GRADOS[g] if ESTADOS_INC[g][n].get() == True)
        l1_num.config(text=f"{llego}"); l2_num.config(text=f"{falto}"); l3_num.config(text=f"{ret}"); l4_num.config(text=f"{inc}")

    def cargar_grado():
        for w in lista_frame.winfo_children(): w.destroy()
        g = GRADO_ACTUAL.get()
        titulo_grado.config(text=f"  {g} - Lista Completa")
        for nombre in GRADOS.get(g, []):
            fila = tk.Frame(lista_frame, bg=BLANCO, padx=10, pady=6); fila.pack(fill="x")
            tk.Label(fila, text=nombre, bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11), width=40, anchor="w").pack(side="left")
            for val, txt in [("Asistio","✅ Asistió"),("Falto","❌ Faltó"),("Retardo","⏰ Retardo")]:
                tk.Radiobutton(fila, text=txt, variable=ESTADOS[g][nombre], value=val, bg=BLANCO, fg=GUINDA, font=("Segoe UI", 9), command=actualizar_kpi).pack(side="left", padx=5)
            tk.Checkbutton(fila, text="Incidencia", variable=ESTADOS_INC[g][nombre], bg=BLANCO, fg=GUINDA, font=("Segoe UI", 9), command=actualizar_kpi).pack(side="left", padx=10)
        actualizar_kpi()

    botones_docente = []
    def marcar_docente(btn_activo):
        for b in botones_docente:
            if b == btn_activo: b.config(bg="#8B1A4A", fg=DORADO)
            else: b.config(bg="#611232", fg=BLANCO)
    def mostrar_docente(op, btn=None):
        if btn: marcar_docente(btn)
        for w in contenido.winfo_children(): w.destroy()
        if op == "Asistencia": crear_vista_asistencia(contenido)
        elif op == "Justificante": crear_vista_justificante(contenido)
        elif op == "Reporte": crear_vista_reportes(contenido)
        elif op == "Diccionario": vista_diccionario(contenido)
        elif op == "Alertas": vista_motor_alertas(contenido)
        elif op == "Dashboard": vista_dashboard_kpis(contenido)
        else: tk.Label(contenido, text=f"{op}\n\nMódulo en desarrollo", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 16, "bold")).pack(pady=50)
    def btn_menu_docente(texto, op):
        b = tk.Button(menu, text=f"  {texto}", bg="#611232", fg=BLANCO, font=("Segoe UI", 10, "bold"), bd=0, anchor="w", pady=9, cursor="hand2", activebackground="#8B1A4A", activeforeground=DORADO)
        b.config(command=lambda b=b, op=op: mostrar_docente(op, b))
        b.pack(fill="x", padx=10, pady=2); botones_docente.append(b); return b
    btn_menu_docente("✅ Asistencia", "Asistencia")
    btn_menu_docente("📄 Justificante", "Justificante")
    btn_menu_docente("⚠ Reporte / Alerta", "Reporte")
    btn_menu_docente("📖 Diccionario Bilingüe", "Diccionario")
    btn_menu_docente("🔔 Motor de Alertas", "Alertas")
    btn_menu_docente("📊 Dashboard KPIs", "Dashboard")
    btn_salir_d = tk.Button(menu, text="Salir", bg="#8B1A4A", fg=BLANCO, font=("Segoe UI", 9, "bold"), bd=0, padx=14, pady=6, cursor="hand2", command=cerrar_sesion)
    btn_salir_d.place(relx=1.0, rely=1.0, x=-12, y=-12, anchor="se")
    mostrar_docente("Asistencia", botones_docente[0])

# ===== DIRECTOR =====
def vista_directivo():
    limpiar(); ventana.configure(bg=BLANCO)
    menu = tk.Frame(ventana, bg="#611232", width=280); menu.pack(side="left", fill="y"); menu.pack_propagate(False)
    tk.Label(menu, text="DIRECTOR\nPANEL", bg="#611232", fg=BLANCO, font=("Segoe UI", 18, "bold"), justify="left").pack(anchor="w", padx=20, pady=20)
    tk.Frame(menu, bg=DORADO, height=3, width=60).pack(anchor="w", padx=20, pady=5)
    tk.Label(menu, text=f"{USUARIO_ACTUAL['nombre']}", bg="#611232", fg=DORADO, font=("Segoe UI", 10, "bold"), anchor="w").pack(anchor="w", padx=20, pady=(5,0))
    contenido = tk.Frame(ventana, bg=BLANCO); contenido.pack(side="right", fill="both", expand=True)

    def vista_resumen(parent):
        try:
            con = conectar(); cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Asistio'"); asist = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Falto'"); falt = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND estado='Retardo'"); ret = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=CURRENT_DATE AND tiene_incidencia=1"); inc = cur.fetchone()[0]
            con.close()
        except: asist, falt, ret, inc = 0,0,0,0
        izq = tk.Frame(parent, bg=GUINDA, width=280); izq.pack(side="left", fill="y"); izq.pack_propagate(False)
        tk.Label(izq, text="Control de\nAsistencia", bg=GUINDA, fg=BLANCO, font=("Segoe UI", 18, "bold"), justify="left").pack(anchor="w", padx=20, pady=15)
        def tarjeta(titulo, num, sub):
            c = tk.Frame(izq, bg=BLANCO); c.pack(fill="x", padx=15, pady=4)
            tk.Frame(c, bg=DORADO, height=2).pack(fill="x")
            f = tk.Frame(c, bg=BLANCO, padx=8, pady=5); f.pack(fill="x")
            tk.Label(f, text=titulo, bg=BLANCO, fg=GUINDA, font=("Segoe UI", 7, "bold")).pack(anchor="w")
            tk.Label(f, text=str(num), bg=BLANCO, fg=GUINDA, font=("Segoe UI", 18, "bold")).pack(anchor="w")
            tk.Label(f, text=sub, bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 7)).pack(anchor="w")
        tarjeta("ASISTIERON", asist, "Presentes hoy"); tarjeta("FALTARON", falt, "Sin justificar"); tarjeta("RETARDOS", ret, "Llegadas tarde"); tarjeta("INCIDENCIAS", inc, "Reportes / incidencias")
        cont = tk.Frame(parent, bg=BLANCO); cont.pack(side="right", fill="both", expand=True)
        tk.Label(cont, text="Resumen General - Datos reales de la base de datos", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=15, pady=20)
        tk.Label(cont, text=f"Hoy: {asist} asistieron, {falt} faltaron, {ret} retardos, {inc} incidencias.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=15)
        try:
            import matplotlib.pyplot as plt
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            from datetime import timedelta
            con = conectar(); cur = con.cursor()
            dias=[]; vals_asis=[]; vals_falt=[]
            for i in range(6,-1,-1):
                d = datetime.now().date() - timedelta(days=i); dias.append(d.strftime("%d/%m"))
                cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=%s AND estado='Asistio'", (d,)); vals_asis.append(cur.fetchone()[0])
                cur.execute("SELECT COUNT(*) FROM asistencia WHERE fecha=%s AND estado='Falto'", (d,)); vals_falt.append(cur.fetchone()[0])
            cur.execute("SELECT a.nombre_completo, COUNT(*) as c FROM asistencia s JOIN alumnos a ON a.id=s.alumno_id WHERE s.estado='Falto' GROUP BY a.nombre_completo ORDER BY c DESC LIMIT 5")
            top = cur.fetchall(); con.close()
            fig, axes = plt.subplots(1,3, figsize=(9,2.8)); fig.patch.set_facecolor(BLANCO)
            # MODIFICACIÓN 1 - PORCENTAJE QUE SÍ SE VE: texto blanco en negritas + colores claros
            hay_datos = (asist+falt+ret) > 0
            if hay_datos:
                valores_pie = [asist, falt, ret]
                etiquetas_pie = ["Asistió","Faltó","Retardo"]
                colores_pie = ["#2E7D32", "#FFC107", "#FF7043"]  # verde clarito, amarillo, naranja - se ve el % blanco
            else:
                valores_pie = [1]
                etiquetas_pie = ["Sin datos"]
                colores_pie = ["#BDBDBD"]  # gris clarito, no negro
            axes[0].pie(valores_pie, labels=etiquetas_pie, colors=colores_pie, autopct="%1.0f%%",
                        textprops={'color': 'white', 'fontsize': 11, 'weight': 'bold'},
                        wedgeprops={'edgecolor': 'white', 'linewidth': 2})
            axes[0].set_title("Hoy", color=GUINDA, fontsize=9, fontweight="bold")
            axes[1].bar(dias, vals_asis, color="#4E0F27", label="Asistió"); axes[1].bar(dias, vals_falt, bottom=vals_asis, color="#C9A86A", label="Faltó")
            axes[1].set_title("Últimos 7 días", color=GUINDA, fontsize=9, fontweight="bold"); axes[1].legend(fontsize=7)
            if top:
                axes[2].barh([t[0].split()[0] for t in top], [t[1] for t in top], color="#B22222"); axes[2].set_title("Más faltas", color=GUINDA, fontsize=9, fontweight="bold")
            for ax in axes: ax.set_facecolor(BLANCO); ax.tick_params(colors=GUINDA, labelsize=7)
            canvas = FigureCanvasTkAgg(fig, master=cont); canvas.draw(); canvas.get_tk_widget().pack(fill="x", padx=15, pady=10)
        except Exception as e:
            tk.Label(cont, text=f"Gráficas no disponibles: {e}", bg=BLANCO, fg="#8A7A70").pack(anchor="w", padx=15)

    def vista_actividad_docente(parent):
        header = tk.Frame(parent, bg=BLANCO); header.pack(fill="x", padx=30, pady=(20,10))
        tk.Label(header, text="✦ Actividad Docente - Últimos Movimientos", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 18, "bold")).pack(anchor="w")
        tk.Label(header, text="Resumen de justificantes, asistencias y reportes registrados en la DB", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", pady=5)
        try:
            con = conectar(); cur = con.cursor(dictionary=True)
            cur.execute("SELECT COUNT(*) as c FROM justificantes"); n_j = cur.fetchone()['c']
            cur.execute("SELECT COUNT(*) as c FROM asistencia WHERE fecha=CURRENT_DATE"); n_a = cur.fetchone()['c']
            cur.execute("SELECT COUNT(*) as c FROM reportes_alerta"); n_r = cur.fetchone()['c']
            cur.execute("SELECT COUNT(*) as c FROM usuarios WHERE rol='docente'"); n_d = cur.fetchone()['c']
            cur.execute("SELECT * FROM justificantes ORDER BY fecha_registro DESC LIMIT 5"); ult_j = cur.fetchall()
            con.close()
        except: n_j=n_a=n_r=n_d=0; ult_j=[]
        kpi_frame = tk.Frame(parent, bg=BLANCO, padx=20, pady=10); kpi_frame.pack(fill="x")
        def kpi(titulo, num, color, emoji):
            f = tk.Frame(kpi_frame, bg=BLANCO, padx=15, pady=12, highlightbackground="#EADDC8", highlightthickness=1); f.pack(side="left", padx=8, expand=True, fill="x")
            tk.Frame(f, bg=color, height=4).pack(fill="x", pady=(0,8))
            tk.Label(f, text=f"{emoji} {titulo}", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 8, "bold")).pack(anchor="w")
            tk.Label(f, text=str(num), bg=BLANCO, fg=GUINDA, font=("Segoe UI", 22, "bold")).pack(anchor="w")
            tk.Label(f, text="registros en DB", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 8)).pack(anchor="w")
        kpi("JUSTIFICANTES", n_j, DORADO, "📄"); kpi("ASISTENCIAS HOY", n_a, GUINDA, "✅"); kpi("REPORTES ALERTA", n_r, "#B22222", "⚠"); kpi("DOCENTES ACTIVOS", n_d, "#8B5A2B", "👩‍🏫")
        tk.Label(parent, text="  Últimos justificantes:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=30, pady=(10,5))
        for j in ult_j:
            card = tk.Frame(parent, bg=BEIGE_CLARO, padx=12, pady=8); card.pack(fill="x", padx=30, pady=3)
            tk.Label(card, text=f"• {j['fecha_registro']} - Justificante: {j['alumno_nombre']} - {j['motivo']} - {j['grado_grupo']}", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10)).pack(anchor="w")

    def vista_reportes_director(parent):
        tk.Label(parent, text="Reportes - Todos los grupos", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
        tk.Label(parent, text="Aquí el director ve todos los reportes y justificantes que suben los 6 docentes", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,10))
        filtros = tk.Frame(parent, bg=BLANCO); filtros.pack(fill="x", padx=25, pady=5)
        tk.Label(filtros, text="Ver:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 10, "bold")).pack(side="left")
        tipo_var = tk.StringVar(value="Todos"); grupo_var = tk.StringVar(value="Todos los grupos"); buscar_var = tk.StringVar()
        ttk.Combobox(filtros, textvariable=tipo_var, values=["Todos","Reportes de Alerta","Justificantes"], state="readonly", width=20).pack(side="left", padx=8)
        ttk.Combobox(filtros, textvariable=grupo_var, values=["Todos los grupos"]+list(GRADOS.keys()), state="readonly", width=18).pack(side="left", padx=8)
        tk.Entry(filtros, textvariable=buscar_var, font=("Segoe UI", 10), width=28).pack(side="left", padx=8)
        tk.Label(filtros, text="Buscar alumno...", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 8)).pack(side="left")
        lbl_total = tk.Label(parent, text="", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")); lbl_total.pack(anchor="w", padx=25, pady=5)
        kpi = tk.Frame(parent, bg=BLANCO); kpi.pack(fill="x", padx=25, pady=5)
        lbl_alertas = tk.Label(kpi, text="⚠ Alertas: 0", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10, "bold"), padx=12, pady=6); lbl_alertas.pack(side="left", padx=(0,8))
        lbl_just = tk.Label(kpi, text="📄 Justificantes: 0", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10, "bold"), padx=12, pady=6); lbl_just.pack(side="left", padx=8)
        lbl_alto = tk.Label(kpi, text="🔴 Riesgo Alto: 0", bg="#FFE0E0", fg="#8B0000", font=("Segoe UI", 10, "bold"), padx=12, pady=6); lbl_alto.pack(side="left", padx=8)
        cols = ("Fecha","Tipo","Alumno","Grupo","Docente","Detalle")
        tree = ttk.Treeview(parent, columns=cols, show="headings", height=14)
        for c in cols: tree.heading(c, text=c); tree.column(c, width=140 if c not in ("Alumno","Detalle") else 200)
        tree.column("Fecha", width=110); tree.column("Tipo", width=130)
        tree.pack(fill="both", expand=True, padx=25, pady=10)
        scroll = tk.Scrollbar(parent, orient="vertical", command=tree.yview); tree.configure(yscrollcommand=scroll.set)
        detalle = tk.Label(parent, text="Selecciona un reporte para ver el detalle completo", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 10), wraplength=900, justify="left", anchor="w", padx=12, pady=8)
        detalle.pack(fill="x", padx=25, pady=(0,10))
        def on_select(e):
            sel = tree.selection()
            if not sel: return
            vals = tree.item(sel[0])["values"]
            detalle.config(text=f"{vals[1]}  •  {vals[2]}  •  {vals[3]}  •  Docente: {vals[4]}  •  Fecha: {vals[0]}\nDetalle: {vals[5]}")
        tree.bind("<<TreeviewSelect>>", on_select)
        def cargar():
            for i in tree.get_children(): tree.delete(i)
            try:
                con = conectar(); cur = con.cursor(dictionary=True)
                cur.execute("SELECT COUNT(*) as c FROM reportes_alerta"); n_a = cur.fetchone()['c']
                cur.execute("SELECT COUNT(*) as c FROM justificantes"); n_j = cur.fetchone()['c']
                cur.execute("SELECT COUNT(*) as c FROM reportes_alerta WHERE nivel_riesgo='Alto'"); n_alto = cur.fetchone()['c']
                lbl_alertas.config(text=f"⚠ Alertas: {n_a}"); lbl_just.config(text=f"📄 Justificantes: {n_j}"); lbl_alto.config(text=f"🔴 Riesgo Alto: {n_alto}")
                rows = []
                if tipo_var.get() in ("Todos","Reportes de Alerta"):
                    cur.execute("SELECT * FROM reportes_alerta ORDER BY fecha DESC")
                    for r in cur.fetchall(): rows.append((str(r['fecha']), "⚠ Alerta - "+r['tipo'], r['alumno_nombre'], r['grado_grupo'], r['docente'], f"{r['nivel_riesgo']} | {r['descripcion']} | Acción: {r['accion_propuesta']}"))
                if tipo_var.get() in ("Todos","Justificantes"):
                    cur.execute("SELECT * FROM justificantes ORDER BY fecha_falta DESC")
                    for r in cur.fetchall(): rows.append((str(r['fecha_falta']), "📄 Justificante - "+r['motivo'], r['alumno_nombre'], r['grado_grupo'], r['docente'], f"{r['num_dias']} día(s) | Tutor: {r['tutor']} | {r['descripcion']}"))
                con.close()
                filtrados = []
                for row in rows:
                    if grupo_var.get() != "Todos los grupos" and grupo_var.get() not in row[3]: continue
                    if buscar_var.get().strip() and buscar_var.get().strip().lower() not in row[2].lower(): continue
                    filtrados.append(row)
                for row in filtrados: tree.insert("", "end", values=row)
                lbl_total.config(text=f"Mostrando {len(filtrados)} reportes")
            except Exception as e: lbl_total.config(text=f"Error: {e}")
        tk.Button(filtros, text="🔍 BUSCAR", bg=GUINDA, fg="white", font=("Segoe UI", 9, "bold"), bd=0, padx=14, pady=4, command=cargar).pack(side="left", padx=8)
        tk.Button(filtros, text="🔄 ACTUALIZAR", bg=DORADO, fg=GUINDA, font=("Segoe UI", 9, "bold"), bd=0, padx=12, pady=4, command=cargar).pack(side="left", padx=4)
        cargar()
        def imprimir_reporte_seleccionado():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Falta", "Primero selecciona un reporte en la tabla para imprimirlo")
                return
            vals = tree.item(sel[0])["values"]
            fecha, tipo, alumno, grupo, docente, detalle_txt = vals[0], vals[1], vals[2], vals[3], vals[4], vals[5]
            carpeta = "reportes_impresos"
            if not os.path.exists(carpeta):
                os.makedirs(carpeta)
            nombre_archivo = f"Reporte_{str(alumno).replace(' ', '_')}_{str(fecha).replace('/', '-')}.html"
            ruta = os.path.join(carpeta, nombre_archivo)
            html = f"""<html><head><meta charset='utf-8'>
            <style>
                body {{ font-family: Arial; margin: 40px; color: #4E0F27; }}
                .header {{ background: #611232; color: white; padding: 20px; text-align: center; }}
                .header h1 {{ margin: 0; }}
                .caja {{ border: 2px solid #C9A86A; padding: 20px; margin-top: 20px; }}
                .dato {{ margin: 10px 0; font-size: 16px; }}
                .dato b {{ color: #611232; }}
                .detalle {{ background: #F5F0E6; padding: 15px; margin-top: 15px; font-size: 15px; }}
                .firma {{ margin-top: 60px; display: flex; justify-content: space-between; }}
                .firma div {{ border-top: 1px solid #000; width: 200px; text-align: center; padding-top: 5px; }}
                @media print {{ .no-print {{ display: none; }} }}
            </style></head><body>
            <div class='header'><h1>PRIMARIA NEZAHUALCÓYOTL</h1><p>Reporte de Alerta Temprana</p></div>
            <div class='caja'>
                <div class='dato'><b>Alumno:</b> {alumno}</div>
                <div class='dato'><b>Grupo:</b> {grupo}</div>
                <div class='dato'><b>Docente que lo reportó:</b> {docente}</div>
                <div class='dato'><b>Fecha:</b> {fecha}</div>
                <div class='dato'><b>Tipo:</b> {tipo}</div>
                <div class='detalle'><b>Detalle completo:</b><br><br>{detalle_txt}</div>
            </div>
            <div class='firma'><div>Docente<br>{docente}</div><div>Director<br>Director General</div></div>
            <br><center class='no-print'><button onclick='window.print()' style='padding:12px 30px;background:#611232;color:white;border:none;font-size:16px;cursor:pointer;'>🖨️ IMPRIMIR AHORA</button></center>
            </body></html>"""
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(html)
            webbrowser.open(os.path.abspath(ruta))
            messagebox.showinfo("Listo", f"Se abrió el reporte de {alumno} para imprimir.\n\nEn el navegador dale a IMPRIMIR AHORA o Ctrl+P")
        btns_imprimir = tk.Frame(parent, bg=BLANCO)
        btns_imprimir.pack(fill="x", padx=25, pady=(0,10))
        tk.Button(btns_imprimir, text="🖨️ IMPRIMIR REPORTE SELECCIONADO", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=imprimir_reporte_seleccionado).pack(fill="x")
        tk.Label(btns_imprimir, text="Selecciona un reporte en la tabla de arriba y luego dale a IMPRIMIR. Se abre en el navegador y ahí lo imprimes o lo guardas como PDF.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 9)).pack(pady=5)

    def vista_control_docentes(parent):
        GUINDA_D = "#7A1020"; GUINDA_CLARO = "#A83246"; CREMA = "#FFF8E7"
        DOCENTES = ["Profa. Ana L.", "Profe. Luis G.", "Profa. Maria P.", "Profe. Jose T.", "Profe. Pedro M.", "Profa. Sofia R."]
        canvas = tk.Canvas(parent, bg=CREMA, highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg=CREMA)
        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        window_id = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(window_id, width=e.width))
        canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
        header = tk.Frame(scroll_frame, bg=GUINDA_D, height=70); header.pack(fill="x")
        tk.Label(header, text="CONTROL DOCENTE - ASISTENCIA DE PROFESORES", font=("Arial Black", 14), bg=GUINDA_D, fg=CREMA).pack(pady=20)
        lbl_cont = tk.Label(scroll_frame, text="0 registros", font=("Arial", 10, "bold"), bg=BEIGE, fg=GUINDA_D); lbl_cont.pack(fill="x", padx=20, pady=10)
        form = tk.Frame(scroll_frame, bg=BLANCO, padx=15, pady=15); form.pack(fill="x", padx=20)
        tk.Label(form, text="DOCENTE", font=("Arial", 9, "bold"), bg=BLANCO, fg=GUINDA_D).pack(anchor="w")
        var_docente = tk.StringVar(value="Selecciona")
        tk.OptionMenu(form, var_docente, *DOCENTES).pack(fill="x", pady=5, ipady=4)
        tk.Label(form, text="MATERIA / GRUPO", font=("Arial", 9, "bold"), bg=BLANCO, fg=GUINDA_D).pack(anchor="w", pady=(10,0))
        entry_materia = tk.Entry(form, bg=CREMA, fg=GUINDA_D, relief="flat", font=("Arial", 11)); entry_materia.pack(fill="x", ipady=7, pady=5); entry_materia.insert(0, "Matemáticas 3A")
        lista = tk.Listbox(scroll_frame, bg=BLANCO, fg=GUINDA_D, font=("Consolas", 9), relief="flat", height=12)
        lbl_status = tk.Label(scroll_frame, text="Listo para registrar", bg=BEIGE, fg=GUINDA_D, font=("Arial", 9))
        def guardar(estado):
            docente = var_docente.get(); materia = entry_materia.get().strip()
            if docente == "Selecciona": messagebox.showwarning("Falta", "Selecciona un docente"); return
            if materia == "": materia = "General"
            try:
                con = conectar(); cur = con.cursor()
                cur.execute("INSERT INTO control_docente (docente, materia_grupo, estado, fecha_hora) VALUES (%s,%s,%s,%s)", (docente, materia, estado, datetime.now()))
                con.commit(); con.close()
                lbl_status.config(text=f"✓ {estado} de {docente} guardado en DB"); actualizar()
            except Exception as e: messagebox.showerror("Error DB", str(e))
        def actualizar():
            lista.delete(0, tk.END)
            try:
                con = conectar(); cur = con.cursor(dictionary=True)
                cur.execute("SELECT * FROM control_docente ORDER BY fecha_hora DESC LIMIT 25")
                rows = cur.fetchall(); con.close()
                for r in rows: lista.insert(tk.END, f"  {r['fecha_hora'].strftime('%d/%m/%Y %H:%M')} - {r['docente']} | {r['materia_grupo']} | {r['estado']}")
                lbl_cont.config(text=f"{len(rows)} registros")
            except: lista.insert(0, "  Sin registros aún...")
        tk.Button(form, text="✓ ASISTENCIA", bg=GUINDA_D, fg="white", font=("Arial", 10, "bold"), relief="flat", pady=10, command=lambda: guardar("Asistencia")).pack(fill="x", pady=3)
        tk.Button(form, text="● RETARDO", bg=DORADO, fg="white", font=("Arial", 10, "bold"), relief="flat", pady=8, command=lambda: guardar("Retardo")).pack(fill="x", pady=3)
        tk.Button(form, text="✕ FALTA", bg=GUINDA_CLARO, fg="white", font=("Arial", 10, "bold"), relief="flat", pady=8, command=lambda: guardar("Falta")).pack(fill="x", pady=3)
        lbl_status.pack(fill="x", padx=20, pady=10); lista.pack(fill="both", expand=True, padx=20, pady=5); actualizar()
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def vista_agregar_alumno(parent):
        tk.Label(parent, text="➕ Agregar Alumno", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
        tk.Label(parent, text="El alumno que agregues aquí le aparecerá al docente en su lista de asistencia.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,15))
        card = tk.Frame(parent, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=20, pady=20); card.pack(fill="x", padx=25, pady=10)
        tk.Label(card, text="Nombre completo del alumno:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        entry_nombre = tk.Entry(card, font=("Segoe UI", 12)); entry_nombre.pack(fill="x", ipady=8, pady=6)
        tk.Label(card, text="Grado:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
        grado_var = tk.StringVar(value="1° Primaria")
        ttk.Combobox(card, textvariable=grado_var, values=list(GRADOS.keys()) if GRADOS else ["1° Primaria","2° Primaria","3° Primaria","4° Primaria","5° Primaria","6° Primaria"], font=("Segoe UI", 11), state="readonly").pack(fill="x", ipady=4, pady=6)
        tk.Label(card, text="Número de lista (déjalo vacío para asignar automático):", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
        entry_num = tk.Entry(card, font=("Segoe UI", 12)); entry_num.pack(fill="x", ipady=8, pady=6)
        tk.Label(parent, text="Alumnos agregados:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=25, pady=(10,5))
        cols = ("ID", "N° Lista", "Nombre", "Grado")
        tree = ttk.Treeview(parent, columns=cols, show="headings", height=10)
        tree.heading("ID", text="ID"); tree.heading("N° Lista", text="N° Lista")
        tree.heading("Nombre", text="Nombre del alumno"); tree.heading("Grado", text="Grado")
        tree.column("ID", width=60); tree.column("N° Lista", width=90)
        tree.column("Nombre", width=400); tree.column("Grado", width=180)
        tree.pack(fill="both", expand=True, padx=25, pady=5)
        def cargar_alumnos():
            for i in tree.get_children(): tree.delete(i)
            try:
                con = conectar(); cur = con.cursor(dictionary=True)
                cur.execute("SELECT a.id, a.numero_lista, a.nombre_completo, g.nombre as grado FROM alumnos a JOIN grados g ON g.id=a.grado_id ORDER BY a.id DESC")
                for r in cur.fetchall():
                    tree.insert("", "end", values=(r['id'], r['numero_lista'], r['nombre_completo'], r['grado']), tags=(r['id'],))
                con.close()
            except Exception as e:
                print("Error cargar alumnos:", e)
        def guardar():
            try: num = int(entry_num.get().strip()) if entry_num.get().strip() else 0
            except: num = 0
            if agregar_un_alumno(entry_nombre.get(), grado_var.get(), num):
                entry_nombre.delete(0,"end"); entry_num.delete(0,"end")
                cargar_alumnos()
        def editar():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Falta", "Selecciona un alumno de la lista de abajo para editarlo"); return
            vals = tree.item(sel[0])["values"]
            alumno_id, num_actual, nombre_actual, grado_actual = vals[0], vals[1], vals[2], vals[3]
            ventana_editar = tk.Toplevel(ventana)
            ventana_editar.title("Editar Alumno")
            ventana_editar.geometry("450x320")
            ventana_editar.configure(bg=BLANCO)
            tk.Label(ventana_editar, text="✏️ Editar Alumno", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 14, "bold")).pack(pady=15)
            tk.Label(ventana_editar, text="Nombre:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            e_nom = tk.Entry(ventana_editar, font=("Segoe UI", 12)); e_nom.pack(fill="x", padx=20, pady=5); e_nom.insert(0, nombre_actual)
            tk.Label(ventana_editar, text="Número de lista:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            e_num = tk.Entry(ventana_editar, font=("Segoe UI", 12)); e_num.pack(fill="x", padx=20, pady=5); e_num.insert(0, str(num_actual))
            tk.Label(ventana_editar, text="Grado:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            g_var = tk.StringVar(value=grado_actual)
            ttk.Combobox(ventana_editar, textvariable=g_var, values=list(GRADOS.keys()) if GRADOS else ["1° Primaria","2° Primaria","3° Primaria","4° Primaria","5° Primaria","6° Primaria"], state="readonly", font=("Segoe UI", 11)).pack(fill="x", padx=20, pady=5)
            def guardar_edicion():
                nuevo_nombre = e_nom.get().strip()
                if not nuevo_nombre:
                    messagebox.showwarning("Falta", "Escribe el nombre"); return
                try: nuevo_num = int(e_num.get().strip())
                except: nuevo_num = num_actual
                try:
                    con = conectar(); cur = con.cursor()
                    cur.execute("SELECT id FROM grados WHERE nombre=%s", (g_var.get(),))
                    r = cur.fetchone()
                    gid = r[0] if r else None
                    cur.execute("UPDATE alumnos SET nombre_completo=%s, numero_lista=%s, grado_id=%s WHERE id=%s", (nuevo_nombre, nuevo_num, gid, alumno_id))
                    con.commit(); con.close()
                    cargar_datos_db(); cargar_alumnos()
                    ventana_editar.destroy()
                    messagebox.showinfo("Listo", "Alumno actualizado correctamente")
                except Exception as e: messagebox.showerror("Error", str(e))
            tk.Button(ventana_editar, text="GUARDAR CAMBIOS", bg="#611232", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=guardar_edicion).pack(fill="x", padx=20, pady=15)
        def eliminar():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Falta", "Selecciona un alumno de la lista de abajo para eliminarlo"); return
            vals = tree.item(sel[0])["values"]
            if not messagebox.askyesno("¿Eliminar?", f"¿Seguro que quieres eliminar a {vals[2]}?\nSe borrará también su asistencia."):
                return
            try:
                con = conectar(); cur = con.cursor()
                cur.execute("DELETE FROM asistencia WHERE alumno_id=%s", (vals[0],))
                cur.execute("DELETE FROM alumnos WHERE id=%s", (vals[0],))
                con.commit(); con.close()
                cargar_datos_db(); cargar_alumnos()
                messagebox.showinfo("Listo", "Alumno eliminado")
            except Exception as e: messagebox.showerror("Error", str(e))
        tk.Button(card, text="AGREGAR ALUMNO", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=guardar).pack(fill="x", pady=12)
        tk.Label(card, text="Tip: si no escribes número de lista, se le asigna el siguiente disponible.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 9)).pack(anchor="w")
        btns = tk.Frame(parent, bg=BLANCO); btns.pack(fill="x", padx=25, pady=10)
        tk.Button(btns, text="✏️ EDITAR", bg=DORADO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=editar).pack(side="left", fill="x", expand=True, padx=(0,5))
        tk.Button(btns, text="🗑️ ELIMINAR", bg="#B22222", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=eliminar).pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(btns, text="🔄 ACTUALIZAR", bg="#611232", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=cargar_alumnos).pack(side="left", fill="x", expand=True, padx=(5,0))
        cargar_alumnos()

    # ===== MODIFICACIÓN 2 - NUEVO: AGREGAR DOCENTE IGUALITO AL DE ALUMNO =====
    def vista_agregar_docente(parent):
        tk.Label(parent, text="👩‍🏫 Agregar Docente", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
        tk.Label(parent, text="El docente que agregues aquí ya podrá iniciar sesión con su usuario y contraseña.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,15))
        card = tk.Frame(parent, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=20, pady=20); card.pack(fill="x", padx=25, pady=10)
        tk.Label(card, text="Nombre completo del docente:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        entry_nombre = tk.Entry(card, font=("Segoe UI", 12)); entry_nombre.pack(fill="x", ipady=8, pady=6)
        tk.Label(card, text="Usuario (ej: ana.1a):", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
        entry_usuario = tk.Entry(card, font=("Segoe UI", 12)); entry_usuario.pack(fill="x", ipady=8, pady=6)
        tk.Label(card, text="Contraseña:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
        entry_pass = tk.Entry(card, font=("Segoe UI", 12), show="•"); entry_pass.pack(fill="x", ipady=8, pady=6)
        tk.Label(card, text="Grupo asignado:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(8,0))
        grupo_var = tk.StringVar(value="1° Primaria")
        ttk.Combobox(card, textvariable=grupo_var, values=["1° Primaria","2° Primaria","3° Primaria","4° Primaria","5° Primaria","6° Primaria"], font=("Segoe UI", 11), state="readonly").pack(fill="x", ipady=4, pady=6)
        tk.Label(parent, text="Docentes agregados:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 13, "bold")).pack(anchor="w", padx=25, pady=(10,5))
        cols = ("ID", "Nombre", "Usuario", "Grupo", "Estado")
        tree = ttk.Treeview(parent, columns=cols, show="headings", height=10)
        for c in cols: tree.heading(c, text=c)
        tree.column("ID", width=60); tree.column("Nombre", width=220); tree.column("Usuario", width=150); tree.column("Grupo", width=160); tree.column("Estado", width=120)
        tree.pack(fill="both", expand=True, padx=25, pady=5)
        def cargar_docentes():
            for i in tree.get_children(): tree.delete(i)
            try:
                con = conectar(); cur = con.cursor(dictionary=True)
                cur.execute("SELECT id, nombre, usuario, grupo_asignado, estado FROM usuarios WHERE rol='docente' ORDER BY id DESC")
                for r in cur.fetchall():
                    tree.insert("", "end", values=(r['id'], r['nombre'], r['usuario'], r.get('grupo_asignado') or "", r['estado']), tags=(r['id'],))
                con.close()
            except Exception as e:
                print("Error cargar docentes:", e)
        def guardar():
            if agregar_un_docente(entry_nombre.get(), entry_usuario.get(), entry_pass.get(), grupo_var.get()):
                entry_nombre.delete(0,"end"); entry_usuario.delete(0,"end"); entry_pass.delete(0,"end")
                cargar_docentes()
        def editar():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Falta", "Selecciona un docente de la lista de abajo para editarlo"); return
            vals = tree.item(sel[0])["values"]
            doc_id, nombre_actual, usuario_actual, grupo_actual, estado_actual = vals[0], vals[1], vals[2], vals[3], vals[4]
            ventana_editar = tk.Toplevel(ventana)
            ventana_editar.title("Editar Docente")
            ventana_editar.geometry("450x380")
            ventana_editar.configure(bg=BLANCO)
            tk.Label(ventana_editar, text="✏️ Editar Docente", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 14, "bold")).pack(pady=15)
            tk.Label(ventana_editar, text="Nombre:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            e_nom = tk.Entry(ventana_editar, font=("Segoe UI", 12)); e_nom.pack(fill="x", padx=20, pady=5); e_nom.insert(0, nombre_actual)
            tk.Label(ventana_editar, text="Usuario:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            e_usu = tk.Entry(ventana_editar, font=("Segoe UI", 12)); e_usu.pack(fill="x", padx=20, pady=5); e_usu.insert(0, usuario_actual)
            tk.Label(ventana_editar, text="Nueva contraseña (déjala vacía si no la quieres cambiar):", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            e_pass = tk.Entry(ventana_editar, font=("Segoe UI", 12), show="•"); e_pass.pack(fill="x", padx=20, pady=5)
            tk.Label(ventana_editar, text="Grupo asignado:", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=20)
            g_var = tk.StringVar(value=grupo_actual if grupo_actual else "1° Primaria")
            ttk.Combobox(ventana_editar, textvariable=g_var, values=["1° Primaria","2° Primaria","3° Primaria","4° Primaria","5° Primaria","6° Primaria"], state="readonly", font=("Segoe UI", 11)).pack(fill="x", padx=20, pady=5)
            def guardar_edicion():
                nuevo_nombre = e_nom.get().strip()
                nuevo_usuario = e_usu.get().strip().lower()
                nueva_pass = e_pass.get().strip()
                if not nuevo_nombre or not nuevo_usuario:
                    messagebox.showwarning("Falta", "Escribe nombre y usuario"); 
                try:
                    con = conectar(); cur = con.cursor()
                    if nueva_pass:
                        cur.execute("UPDATE usuarios SET nombre=%s, usuario=%s, password=%s, grupo_asignado=%s WHERE id=%s AND rol='docente'", (nuevo_nombre, nuevo_usuario, nueva_pass, g_var.get(), doc_id))
                    else:
                        cur.execute("UPDATE usuarios SET nombre=%s, usuario=%s, grupo_asignado=%s WHERE id=%s AND rol='docente'", (nuevo_nombre, nuevo_usuario, g_var.get(), doc_id))
                    con.commit(); con.close()
                    cargar_docentes()
                    ventana_editar.destroy()
                    messagebox.showinfo("Listo", "Docente actualizado correctamente")
                except Exception as e: messagebox.showerror("Error", str(e))
            tk.Button(ventana_editar, text="GUARDAR CAMBIOS", bg="#611232", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=guardar_edicion).pack(fill="x", padx=20, pady=15)
        def eliminar():
            sel = tree.selection()
            if not sel:
                messagebox.showwarning("Falta", "Selecciona un docente de la lista de abajo para eliminarlo"); return
            vals = tree.item(sel[0])["values"]
            if not messagebox.askyesno("¿Eliminar?", f"¿Seguro que quieres eliminar al docente {vals[1]} ({vals[2]})?\nYa no podrá entrar al sistema."):
                return
            try:
                con = conectar(); cur = con.cursor()
                cur.execute("DELETE FROM usuarios WHERE id=%s AND rol='docente'", (vals[0],))
                con.commit(); con.close()
                cargar_docentes()
                messagebox.showinfo("Listo", "Docente eliminado")
            except Exception as e: messagebox.showerror("Error", str(e))
        tk.Button(card, text="AGREGAR DOCENTE", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=guardar).pack(fill="x", pady=12)
        tk.Label(card, text="Tip: el usuario es con el que el docente va a entrar. Ej: ana.1a", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 9)).pack(anchor="w")
        btns = tk.Frame(parent, bg=BLANCO); btns.pack(fill="x", padx=25, pady=10)
        tk.Button(btns, text="✏️ EDITAR", bg=DORADO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=editar).pack(side="left", fill="x", expand=True, padx=(0,5))
        tk.Button(btns, text="🗑️ ELIMINAR", bg="#B22222", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=eliminar).pack(side="left", fill="x", expand=True, padx=5)
        tk.Button(btns, text="🔄 ACTUALIZAR", bg="#611232", fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=cargar_docentes).pack(side="left", fill="x", expand=True, padx=(5,0))
        cargar_docentes()

    def vista_carga_masiva(parent):
        tk.Label(parent, text="📂 Carga Masiva de Excel", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
        tk.Label(parent, text="Sube UN SOLO Excel con 2 pestañas: Alumnos + Docentes.", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25, pady=(0,5))
        tk.Label(parent, text="⚠ OJO: Esto BORRA los alumnos actuales y mete los del Excel. Los docentes se actualizan / agregan, no se borran.", bg="#FFE0E0", fg="#8B0000", font=("Segoe UI", 11, "bold"), padx=12, pady=8).pack(anchor="w", padx=25, pady=10)
        card = tk.Frame(parent, bg=BLANCO, highlightbackground="#EADDC8", highlightthickness=1, padx=20, pady=20); card.pack(fill="x", padx=25, pady=10)
        tk.Label(card, text="Formato del Excel (MISMO ARCHIVO, 2 pestañas):", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        tk.Label(card, text="Pestaña 'Alumnos':  Grado  |  Numero_Lista  |  Nombre_Completo\nEjemplo:  1° Primaria  |  1  |  Juan Perez Lopez\n\nPestaña 'Docentes':  Nombre  |  Usuario  |  Password  |  Rol  |  Grupo_Asignado\nEjemplo:  Profa. Ana  |  ana.1a  |  ANA-1A-2026  |  docente  |  1° Primaria", bg=BEIGE_CLARO, fg=GUINDA, font=("Consolas", 11), justify="left", padx=10, pady=10).pack(fill="x", pady=8)
        lbl_archivo = tk.Label(card, text="Ningún archivo seleccionado", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 10)); lbl_archivo.pack(anchor="w", pady=5)
        lbl_status = tk.Label(card, text="", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 10, "bold")); lbl_status.pack(anchor="w", pady=5)
        ruta_var = {"ruta": ""}
        def elegir():
            ruta = filedialog.askopenfilename(title="Selecciona tu Excel", filetypes=[("Excel", "*.xlsx *.xls"), ("Todos", "*.*")])
            if ruta: ruta_var["ruta"] = ruta; lbl_archivo.config(text=f"Archivo: {ruta}")
        def cargar():
            if not ruta_var["ruta"]: messagebox.showwarning("Falta archivo", "Primero elige un Excel"); return
            cargar_masiva_excel(ruta_var["ruta"], lbl_status)
        tk.Button(card, text="📂 ELEGIR EXCEL", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 11, "bold"), bd=0, pady=10, command=elegir).pack(fill="x", pady=6)
        tk.Button(card, text="🚀 CARGAR ALUMNOS + DOCENTES", bg="#611232", fg="white", font=("Segoe UI", 12, "bold"), bd=0, pady=12, command=cargar).pack(fill="x", pady=6)
        try:
            con = conectar(); cur = con.cursor()
            cur.execute("SELECT COUNT(*) FROM alumnos"); total = cur.fetchone()[0]; con.close()
            tk.Label(card, text=f"Alumnos actuales en la base: {total}", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=8)
        except: pass

    def vista_acerca(parent):
        tk.Label(parent, text="ℹ️ Acerca de", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=25, pady=(20,2))
        tk.Label(parent, text="Sistema Alerta Temprana - Primaria Nezahualcóyotl", bg=BLANCO, fg="#8A7A70", font=("Segoe UI", 11)).pack(anchor="w", padx=25)
        tk.Label(parent, text="Cambio realizado por: Marco Mendoza - Equipo 3\nVersión 1.0 - Ciclo 2025-2026", bg=BEIGE_CLARO, fg=GUINDA, font=("Segoe UI", 12, "bold"), padx=15, pady=15).pack(anchor="w", padx=25, pady=20)

    botones_director = []
    def marcar_director(btn_activo):
        for b in botones_director:
            if b == btn_activo: b.config(bg="#8B1A4A", fg=DORADO)
            else: b.config(bg="#611232", fg=BLANCO)
    def mostrar_director(op, btn=None):
        if btn: marcar_director(btn)
        for w in contenido.winfo_children(): w.destroy()
        if op == "Resumen": vista_resumen(contenido)
        elif op == "Actividad": vista_actividad_docente(contenido)
        elif op == "Docentes": vista_control_docentes(contenido)
        elif op == "Reportes": vista_reportes_director(contenido)
        elif op == "AgregarAlumno": vista_agregar_alumno(contenido)
        elif op == "AgregarDocente": vista_agregar_docente(contenido)
        elif op == "CargaMasiva": vista_carga_masiva(contenido)
        elif op == "Diccionario": vista_diccionario(contenido)
        elif op == "Configuración": pass
        elif op == "Alertas": vista_motor_alertas(contenido)
        elif op == "Dashboard": vista_dashboard_kpis(contenido)
        elif op == "Aprobar": vista_aprobar_cuentas(contenido)
        elif op == "Contrasenas": vista_gestionar_contrasenas(contenido)
        elif op == "Acerca": vista_acerca(contenido)
        else: tk.Label(contenido, text=f"{op}\n\nMódulo en desarrollo", bg=BLANCO, fg=GUINDA, font=("Segoe UI", 16, "bold")).pack(pady=50)
    def btn_menu(texto, op, color=BLANCO):
        b = tk.Button(menu, text=f"  {texto}", bg="#611232", fg=color, font=("Segoe UI", 10, "bold"), bd=0, anchor="w", pady=9, cursor="hand2", activebackground="#8B1A4A", activeforeground=DORADO)
        b.config(command=lambda b=b, op=op: mostrar_director(op, b))
        b.pack(fill="x", padx=10, pady=2); botones_director.append(b); return b
    btn_menu("Resumen General", "Resumen", BLANCO)
    btn_menu("✅ Aprobar Cuentas", "Aprobar", DORADO)
    btn_menu("Actividad Docente", "Actividad", DORADO)
    btn_menu("Docentes", "Docentes")
    btn_menu("Reportes", "Reportes")
    btn_menu("➕ Agregar Alumno", "AgregarAlumno")
    btn_menu("👩‍🏫 Agregar Docente", "AgregarDocente")
    btn_menu("📂 Carga Masiva Excel", "CargaMasiva")
    btn_menu("📖 Diccionario Bilingüe", "Diccionario")
    btn_menu("Configuración", "Config")
    btn_menu("🔔 Motor de Alertas", "Alertas")
    btn_menu("📊 Dashboard KPIs", "Dashboard")
    btn_menu("🔐 Administrar Contraseñas", "Contrasenas")
    btn_menu("ℹ️ Acerca de", "Acerca")
    btn_salir = tk.Button(menu, text="Salir", bg="#8B1A4A", fg=BLANCO, font=("Segoe UI", 9, "bold"), bd=0, padx=14, pady=6, cursor="hand2", activebackground="#A52A5A", activeforeground=BLANCO, command=cerrar_sesion)
    btn_salir.place(relx=1.0, rely=1.0, x=-12, y=-12, anchor="se")
    btn_salir.lift()
    try:
        alertas_top = obtener_alertas_activas()
        rojas_top = sum(1 for a in alertas_top if a['nivel']=='Alto')
        tk.Button(ventana, text=f"🔔 {len(alertas_top)}  •  🔴 {rojas_top}", bg="#B22222" if rojas_top>0 else "#2E7D32", fg="white", font=("Segoe UI", 10, "bold"), bd=0, padx=12, pady=5, cursor="hand2", command=lambda: mostrar_director("Alertas", botones_director[10])).place(relx=1.0, x=-25, y=10, anchor="ne")
    except: pass
    mostrar_director("Resumen", botones_director[0])

ventana = tk.Tk()
ventana.state('zoomed')
ventana.configure(bg=BEIGE)
pantalla_login()
ventana.mainloop()