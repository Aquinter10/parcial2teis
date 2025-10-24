Ejemplo de como se utiliza el microservicio en localhost:

http://127.0.0.1:5000/?number=12

Modificaria este diseno para solicitarle al otro microservicio los parametros que usan para guardar los calculos, asi este servicio cada vez que se usara enviaria en el formato json los resultados al microservicio del historial, el cual a su vez guardaria los calculos en donde sea que este esa base de datos externa ya sea mediante un cliente http o usando llamados a procedimientos remotos