###diferencia entre map,filter y reduce

los 3 son funciones que actuan sobre un iterable con otra funcion, mao realiza la funcion sobre cada dato del iterable y deuelve un iterable nuevo, filter tambien realiza la funcion sobre cada dato del iterable y devuelve otro iterable pero este iterable solo contiene los datos que hayan cumplido con la condicion puesta en la funcion, y reduce tambien actua sobre un iterable pero este en vez de devolver otro iterable devuelve un solo dato.

###diferencia entre funciones de orden superior, closures y decoradores

las funciones de orden superior reciben o devuelven una funcion mientras el closure se refiere a cuando una funcion tiene otra funcion adentro y recibe los datos de la funcion que lo contiene y los decoradores son funciones que reciben una funcion como argumento usados principalmente para agregar logica a otras funciones sin modificarlas por ejemplo midiendo el tiempo en que se ejecuta una funcion