# Sprint 8 – Urban Grocers API Tests

Este proyecto contiene pruebas automatizadas con **pytest** para validar el campo **`name`**
en la solicitud de creación de kits de productos de la aplicación **Urban Grocers**.

Las pruebas están basadas en la checklist del Sprint 8 y cubren casos positivos y negativos.

---

## 🧪 Casos de prueba cubiertos

1. Nombre con 1 carácter  
2. Nombre con 511 caracteres  
3. Nombre vacío  
4. Nombre con 512 caracteres  
5. Nombre con caracteres especiales  
6. Nombre con espacios  
7. Nombre con números  
8. Solicitud sin el parámetro `name`  
9. Tipo de dato incorrecto (`name` como número)

> ⚠️ Nota: Algunos tests pueden mostrarse como **SKIPPED** debido a que el backend no devuelve
> `authToken`. Este comportamiento es esperado y aceptado según las instrucciones del Sprint.

---

## 📁 Estructura del proyecto

