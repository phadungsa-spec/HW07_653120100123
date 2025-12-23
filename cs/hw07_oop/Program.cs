
namespace hw07_oop;

public class Program
{
    public static void Main(string[] args)
    {
        Circel c = new Circel(2);
        c.circleInfo();

        Rectangle r = new Rectangle(2,4);
        r.rectangleInfo();

        Cylinder cy = new Cylinder(2, 4);
        cy.cylinderInfo();
    }
};

public class Circel
{
    private double radius;

    public double Radius { get; set; } = 1.0;

    public Circel(double radius)
    {
        Radius = radius;
    }

    public double area() => Math.PI * Math.Pow(Radius, 2);

    public void circleInfo()
    {
        System.Console.WriteLine("===== Circle =====");
        System.Console.WriteLine($"Circle [radius: {Radius:N2}, area: {area():N2}]");
    }
};

public class Rectangle
{
    private double width;
    private double height;

    public double Width { get; set; } = 1.0;
    public double Height { get; set; } = 1.0;

    public Rectangle(double width, double height)
    {
        Width = width;
        Height = Width;
    }

    public double area() => Width * Height;

    public void rectangleInfo()
    {
        System.Console.WriteLine("===== Rectangle =====");
        System.Console.WriteLine($"Rectangle  [width: {Width:N2}, height: {Height:N2}, area: {area():N2}]");
    }
};

public class Cylinder
{
    private double radius;
    private double length;

    public double Radius { get; set; } = 1.0;
    public double Length { get; set; } = 1.0;

    public Cylinder(double radius, double length)
    {
        Radius = radius;
        Length = length;
    }

    public double area() => 2 * Math.PI * Radius * (Radius + Length);

    public double volume() => Math.PI * Math.Pow(Radius, 2) * Length;

    public void cylinderInfo()
    {
        System.Console.WriteLine("===== Cylinder =====");
        System.Console.WriteLine($"Cylinder [radius: {Radius:N2}, length: {Length:N2}, area: {area():N2}, volume: {volume():N2}]");
    }
};