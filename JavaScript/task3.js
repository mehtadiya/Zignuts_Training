class Shape{
    area(){
        return 0;
    }
    
}

class Circle extends Shape{
    constructor(r){
        super();
        this.r=r;
    }
     area() {
        return 3.14 * this.r * this.r;
    }

}

class Triangle extends Shape{
    constructor(b,h){
        super();
        this.b=b;
        this.h=h;
    }
     area() {
        return 1/2 * this.b * this.h;
    }
}


let circle1= new Circle(5);
console.log(circle1.area());


let triangle1= new Triangle(10,5);
console.log(triangle1.area());