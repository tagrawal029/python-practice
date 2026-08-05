import java.util.ArrayList;

public class triangle
{
	public static void main(String[] args)
       {
		int[] week1 = new int[1];
		int[] week2 = new int[2];
		int[] week3 = new int[3];
		int[] week4 = new int[4];
		int[] week5 = new int[5];
		int[] week6 = new int[6];
		int[] week7 = new int[7];
		int[] week8 = new int[8];
		int[] week9 = new int[9];
		int[] week10 = new int[10];
		
	int[][] weeks = {week1, week2, week3, week4, week5, week6, week7, week8, week9, week10};


	for (int i = 0; i<weeks.length; i++){
		for(int j = 0; j<weeks[i].length; j++){
			weeks[i][j] = i+j; 
		}

	}
	int temp = 15; 
	int space = 15; 
	for (int i = 0; i<weeks.length; i++){
		//for (space = temp; space>0; space--){
			//System.out.print(" "); 	
			//}		
		for(int j = 0; j<weeks[i].length; j++){
			System.out.print(weeks[i][j] + " ");
			}
		System.out.println();
		//temp--; 
		//if (i>=5){
			//temp--; 
		//}
	}
}
}



