class University{
    constructor(name){
        this.name=name;
        this.departments=[];
    }

    addDepartment(dept){
        this.departments.push(dept);
    }

    removeDepartment(dept){
        this.departments=this.departments.filter(d=>d!=dept);
    }

    displayDepartment(){
        console.log("University ", this.name);
        console.log("Departments ", this.departments);
    }
}


let u1=new University("Darshan");
u1.addDepartment("Btech");
u1.addDepartment("BSC");
u1.addDepartment("Mtech");
u1.addDepartment("BCA");

u1.displayDepartment();

u1.removeDepartment("BCA");

u1.displayDepartment();
