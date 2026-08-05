import java.util.ArrayList;

public class reverse
{
	public static void main(String[] args)
       {
       	int[] array = {1, 2, 7, 5, 8, 3, 6}; 
       	int temp = 0; 
       	for (int i = 0; i<array.length/2; i++){
       			temp = array[i];
       			array[i] = array[array.length-1-i];
       			array[array.length-1-i] = temp; 
       	}
       	for (int elem: array){
       		System.out.print(elem + " "); 
       	}
       }
   }