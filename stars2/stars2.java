class stars2 {
  public static void main(String[] args) {
    String result = ""; 
    for(int i = 1; i <= 5; i++) {
      for(int j = 4; j >= i; j--){
        System.out.print(" ");
      }
      result += "*";
      System.out.print(result);
      System.out.println();
    }
  }
}