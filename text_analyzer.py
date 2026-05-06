import locale
locale.setlocale(locale.LC_ALL,"en_US")
from sys import argv

def func_input_to_list():
    ifile1 = open(argv[1], "r")
    allwords_n = []
    for line in ifile1:
        for wd in line.split():
            allwords_n.append(wd.strip('.,?!()'))
    allwords = [word.lower() for word in allwords_n]
    allwords.sort(key=len)
    allwords.sort()
    ifile1.close()
    return allwords

def func_list_to_dict():
    howmany_words = {}
    for i in func_input_to_list():
        if i in howmany_words:
            howmany_words[i] += 1
        else:
            howmany_words[i] = 1
    howmany_words = sorted(howmany_words.items(), key=lambda x: x[1], reverse=True)
    howmany_words_dict = dict(howmany_words)
    return howmany_words_dict

def func_one_element_list():
    ifile2 = open(argv[1], "r")
    identical = [ifile2.read()]
    ifile2.close()
    return identical

def func_all_chars():
    all_chars = len(func_one_element_list()[0])
    return all_chars

def func_sentence_count():
    sentences_1 = [sentence for element in func_one_element_list() for sentence in element.split('...')]
    sentences_2 = [sentence for element in sentences_1 for sentence in element.split('?')]
    sentences_3 = [sentence for element in sentences_2 for sentence in element.split('!')]
    sentences_4 = [sentence for element in sentences_3 for sentence in element.split('.')]
    sentences_4.pop(-1)
    sentences = sentences_4
    return sentences

def func_all_chars_jw():
    all_chars_jw_1 = [sentence for element in func_sentence_count() for sentence in element.split("\n")]
    all_chars_jw_2 = [sentence for element in all_chars_jw_1 for sentence in element.split("' ")]
    all_chars_jw_3 = [sentence for element in all_chars_jw_2 for sentence in element.split(":")]
    all_chars_jw_4 = [sentence for element in all_chars_jw_3 for sentence in element.split(";")]
    all_chars_jw_5 = [sentence for element in all_chars_jw_4 for sentence in element.split()]
    all_chars_jw_6 = [sentence for element in all_chars_jw_5 for sentence in element.split("(")]
    all_chars_jw_7 = [sentence for element in all_chars_jw_6 for sentence in element.split(")")]
    all_chars_jw_8 = [sentence for element in all_chars_jw_7 for sentence in element.split('"')]
    all_chars_jw_9 = [sentence for element in all_chars_jw_8 for sentence in element.split(',')]
    all_chars_jw = 0
    for element in all_chars_jw_9:
        all_chars_jw = all_chars_jw + len(element)
    return all_chars_jw

def func_word_per_sentence():
    word_per_sentence = '%.2f' % (len(func_input_to_list()) / len(func_sentence_count()))
    return word_per_sentence

def func_longest_words():
    set_allwords = set(func_input_to_list())
    maxlenght = max(len(word) for word in set_allwords)
    longest = [word for word in set_allwords if maxlenght == len(word)]
    longest.sort()
    return longest

def func_shortest_words():
    set_allwords = set(func_input_to_list())
    minlenght = min(len(word) for word in set_allwords)
    shortest = [word for word in set_allwords if minlenght == len(word)]
    shortest.sort()
    return shortest

def func_word_frequencies():
    for word in func_list_to_dict():
        frequency = func_list_to_dict()[word] / len(func_list_to_dict())
    return frequency

def main():
    ofile = open(argv[2], "w")
    ofile.write('Statistics about {:7}:\n'.format(argv[1]))
    ofile.write('{:24}: {}\n' .format('#Words',len(func_input_to_list())))
    ofile.write('{:24}: {}\n'.format('#Sentences', len(func_sentence_count())))
    ofile.write('{:24}: {:.2f}\n'.format('#Words/#Sentences', len(func_input_to_list())/len(func_sentence_count())))
    ofile.write('{:24}: {}\n'.format('#Characters', func_all_chars()))
    ofile.write('{:24}: {}\n'.format('#Characters (Just Words)', func_all_chars_jw()))
    if len(func_shortest_words())==1:
        ofile.write('{:24}: {:25}({:.4f})\n'.format('#The Shortest Word', func_shortest_words()[0], func_list_to_dict()[func_shortest_words()[0]]/len(func_input_to_list()) ))
    else:
        ofile.write('{:24}:\n'.format('#The Shortest Words'))
        for word in func_shortest_words():
            ofile.write('{:25}({:.4f})\n'.format(word, func_list_to_dict()[word]/len(func_input_to_list())))
    if len(func_longest_words())==1:
        ofile.write('{:24}: {:25}({:.4f})\n'.format('#The Longest Word', func_longest_words()[0],func_list_to_dict()[func_longest_words()[0]]/len(func_input_to_list()) ))
    else:
        ofile.write('{:24}:\n'.format('#The Longest Words'))
        for word in func_longest_words():
            ofile.write('{:25}({:.4f})\n'.format(word, func_list_to_dict()[word]/len(func_input_to_list()) ))
    ofile.write('Words and Frequencies   :\n')
    for word in func_list_to_dict():
        ofile.write('{:24}:{:.4f}\n'.format(word, func_list_to_dict()[word] / len(func_input_to_list())))

if __name__ == '__main__':
    main()