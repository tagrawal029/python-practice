import java.util.Scanner;
public class bmi
{
    public static void main(String[] args)
    {
        Scanner input = new Scanner(System.in);
        System.out.println("What is your weight?");
        int weight = input.nextInt();
        System.out.println("What is your height?");
        int height = input.nextInt(); 
        double bmi = (weight*720.0)/((height)*(height));
        System.out.println("BMI: " + bmi);

        if (bmi < 19) {
            System.out.println("Under healthy range");;
        }
        else if (bmi > 25){
            System.out.println("Above healthy range");
        }
        else{
            System.out.println("In healthy range");
        }
    }
}
