import java.util.HashMap;
import java.util.Map;

public class Day9MostFrequent{
    public static void main(String[] args){
        String[] elements = {"a", "b", "c", "a", "c", "a"};
        String elementMostFrequent = mostFrequent(elements);
        System.out.println(elementMostFrequent);
    }

    public static String mostFrequent(String[] elements){
        Map<String, Integer> elementsAndFrequence = new HashMap<>();
        for(String element: elements){
            if(!elementsAndFrequence.containsKey(element)){
                elementsAndFrequence.put(element, 1);
            }else{
                elementsAndFrequence.put(element, elementsAndFrequence.get(element)+1);
            }
        }
        String elementMostFrequent = "";
        int frequenceElementMostFrequent = 0;

        for(String key: elementsAndFrequence.keySet()){
            if(elementsAndFrequence.get(key) > frequenceElementMostFrequent){
                elementMostFrequent = key;
                frequenceElementMostFrequent = elementsAndFrequence.get(key);
            }
        }

        return elementMostFrequent;
    }
}