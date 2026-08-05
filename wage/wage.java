import java.util.Scanner;
public class wage
{
    public static void main(String[] args)
    {
        Scanner input = new Scanner(System.in);
        System.out.println("How many hours did you work?");
        int hours = input.nextInt(); 
        System.out.println("How much are you usually paid per hour?");
        int pay = input.nextInt(); 
        int first40 = hours*pay;
        if (hours > 40){
            double total = 40*pay + (hours-40)*(pay*1.25);
            System.out.println("Total: " + total);

        }
        else{
            System.out.println("Total: " + first40);
        }
    }
}

