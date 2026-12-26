
This question already has answers here:
Removing u in list (8 answers)
Closed last year.

I need to map each Unicode value in final2 with the Unicode values present as keys in the dictionary to print the Devanagari characters in a string. Right now the output generated is an empty list. How do I print the Devanagari characters in a string? devadict is a dictionary containing Unicode values and Devanagari characters.

devadict= {
'u0900':' ऀ',
'u0901':' ँ',
'u0902':' ं',
'u0903': 'ः',
'u0904': 'ऄ',
'u0905': 'अ',
'u0906': 'आ',
'u0907': 'इ',
'u0908': 'ई',
'u0909': 'उ',
'u090A': 'ऊ',
'u090B': 'ऋ',
'u090C': 'ऌ',
'u090D': 'ऍ',
'u090E': 'ऎ',
'u090F': 'ए',
'u0910': 'ऐ',
'u0911': 'ऑ',
'u0912': 'ऒ',
'u0913': 'ओ',
'u0914': 'औ',
'u0915': 'क',
'u0916': 'ख',
'u0917': 'ग',
'u0918': 'घ',
'u0919': 'ङ',
'u091A': 'च',
'u091B': 'छ',
'u091C': 'ज',
'u091D': 'झ',
'u091E': 'ञ',
'u091F': 'ट',
'u0920': 'ठ',
'u0921': 'ड',
'u0922': 'ढ',
'u0923': 'ण',
'u0924': 'त',
'u0925': 'थ',
'u0926': 'द',
'u0927': 'ध',
'u0928': 'न',
'u0929': 'ऩ',
'u092A': 'प',
'u092B': 'फ',
'u092C': 'ब',
'u092D': 'भ',
'u092E': 'म',
'u092F': 'य',
'u0930': 'र',
'u0931': 'ऱ',
'u0932': 'ल',
'u0933': 'ळ',
'u0934': 'ऴ',
'u0935': 'व',
'u0936': 'श',
'u0937': 'ष',
'u0938': 'स',
'u0939': 'ह',
'u093A': 'ऺ',
'u093B': 'ऻ',
'u093C':' ़' ,
'u093D': 'ऽ',
'u093E': 'ा',
'u093F': 'ि',
'u0940': 'ी',
'u0941':' ु',
'u0942':' ू',
'u0943':' ृ',
'u0944':' ॄ',
'u0945':' ॅ',
'u0946':' ॆ',
'u0947':' े',
'u0948':' ै',
'u0949': 'ॉ',
'u094A': 'ॊ',
'u094B': 'ो',
'u094C': 'ौ',
'u094D':' ्',
'u094E': 'ॎ',
'u094F': 'ॏ',
'u0950': 'ॐ',
'u0951':'',
'u0952': '-',
'u0953':' ॓',
'u0954':' ॔',
'u0955':' ॕ',
'u0956': 'ॖ',
'u0957': 'ॗ',
'u0958': 'क़',
'u0959': 'ख़ ',
'u095A': 'ग़ ',
'u095B': 'ज़' ,
'u095C': 'ड़' ,
'u095D': 'ढ़' ,
'u095E': 'फ़' ,
'u095F': 'य़',
'u0960': 'ॠ',
'u0961': 'ॡ' ,
'u0962':' ॢ' ,
'u0963':' ॣ',
'u0964': '।' ,
'u0965': '॥' ,
'u0966': '०' ,
'u0967': '१' ,
'u0968': '२' ,
'u0969': '३' ,
'u096A': '४' ,
'u096B': '५' ,
'u096C': '६' ,
'u096D': '७' ,
'u096E': '८' ,
'u096F': '९',
'u0970': '॰',
'u0971': 'ॱ ',
'u0972': 'ॲ' ,
'u0973': 'ॳ' ,
'u0974': 'ॴ' ,
'u0975': 'ॵ' ,
'u0976': 'ॶ' ,
'u0977': 'ॷ' ,
'u0978': 'ॸ' ,
'u0979': 'ॹ' ,
'u097A': 'ॺ' ,
'u097B': 'ॻ' ,
'u097C': 'ॼ' ,
'u097D': 'ॽ' ,
'u097E': 'ॾ' ,
'u097F': 'ॿ',
}
final2=[(u'\u0938\u0928\u0930\u093e\u092f\u091d\u0930\u094d\u0938  \u093e\u0915 \u090f\u0915\u0947 \u0935\u093f\u0915\u0947\u091f\u0940\u0928 \u091c\u0948\u0924', u'\n\u0907\u0902\u0921\u093f\u092f\u0928 \u092a\u094d\u0930\u093f\u092e\u0940\u092f\u0930 \u0932\u093f\u0917\u0947\u0902\u0924 \u0915\u093e\u0932 \u091c\u093e\u0932\u094d\u0932\u0947 \u0909\u092e\u0933\u0936\u0940\u0915 \u0935\u093e\u0921\u094b\u0935\u092a\u0940 \u092e\u0945\u091a\u0940\u0902\u0924 \u092f\u0947\u091c\u092e\u093e\u0928 \u0938\u0928\u0930\u093e\u092f\u091d\u0930\u094d\u0938 \u0939\u0948\u0926\u0930\u093e\u092c\u093e\u0926 \u092a\u0902\u0917\u0921\u093e\u0928 \u0938\u0927\u094d\u092f\u093e\u091a\u094b \u0935\u0938\u094d\u0924\u093e\u0926 \u092e\u0941\u0902\u092c\u092f \u0907\u0902\u0921\u093f\u092f\u0928\u094d\u0938\u093e\u0915 \u090f\u0915\u0947 \u0935\u093f\u0915\u0947\u091f\u0940\u0902\u0928\u0940 \u0939\u093e\u0930\u092f\u0932\u094b', u'\n\u0967\u096a\u096e \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u093e\u0902\u091a\u094b \u092b\u093e\u091f\u0932\u093e\u0935 \u0915\u0930\u092a\u0940 \u0938\u0928\u0930\u093e\u092f\u091d\u0930\u094d\u0938\u093e\u0928 \u0928\u093f\u0927\u093e\u0930\u0940\u0924 \u0968\u0966 \u0913\u0935\u094d\u0939\u0930\u0940\u0902\u0928\u0940 \u096f \u0935\u093f\u0915\u0947\u091f\u0940 \u0935\u0917\u0921\u093e\u0935\u0928 \u091c\u0948\u0924 \u091c\u094b\u0921\u0932\u0947\u0902', u'\n\u0913\u092a\u0928\u0930 \u0936\u093f\u0916\u0930 \u0927\u0935\u0928\u093e\u0928 \u0938\u0917\u0933\u094d\u092f\u093e\u0902\u0924 \u091a\u0921 \u096a\u096b \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u094b \u0915\u0947\u0932\u094d\u092f\u094b \u0906\u0938\u0932\u094d\u092f\u094b \u0924\u0930\u0940 \u0938\u0928\u0930\u093e\u092f\u091d\u0930\u094d\u0938\u093e\u091a\u094d\u092f\u093e \u091c\u0948\u0924\u093e\u0902\u0924 \u0926\u0940\u092a\u0930 \u0939\u0941\u0921\u093e \u092a\u0930\u094d\u091c\u0933\u094d\u0933\u094b', u'\u0924\u093e\u0923\u0947\u0902 \u0928\u093e\u092c\u093e\u0926 \u0969\u0968 \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u093e\u0902\u091a\u0940 \u0916\u0947\u0933\u0940 \u0915\u0930\u0924\u0928\u093e \u092a\u0902\u0917\u0921\u093e\u0915 \u091c\u0948\u0924 \u092e\u0947\u0933\u094b\u0935\u0928 \u0926\u093f\u0932\u0947\u0902', u'\u0907\u0935\u094d\u0939\u0940\u0928 \u0932\u0947\u0935\u093f\u0938\u093e\u0928 \u0968\u096f, \u0915\u093f\u0930\u094b\u0928 \u092a\u094b\u0932\u093e\u0930\u094d\u0921 \u0906\u0928\u0940 \u0938\u0942\u0930\u094d\u092f\u0915\u0941\u092e\u093e\u0930 \u092f\u093e\u0926\u0935 \u0939\u093e\u0923\u0947\u0902 \u092a\u094d\u0930\u0924\u094d\u092f\u0947\u0915\u0940 \u0968\u096e \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u094b \u0915\u0947\u0932\u094d\u092f\u094b', u'\u0968\u0969 \u092c\u0949\u0932\u093e\u0902\u0928\u0940 \u0968\u096e \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u094b \u0915\u0930\u0942\u0928 \u0924\u094b \u0938\u094d\u091f\u0947\u0928\u0932\u0947\u0915\u093e\u091a\u094b \u0936\u093f\u0915\u093e\u0930 \u0925\u093e\u0930\u0932\u094b', u'\n\u092c\u0947\u0928 \u0915\u091f\u093f\u0902\u0917 \u0930\u093e\u0936\u093f\u0926 \u0916\u093e\u0928\u093e\u091a\u0940 \u0917\u0941\u0917\u0932\u0940 \u0938\u092e\u091c\u0941\u092a\u093e\u0915 \u0905\u092a\u0947\u0936\u0940 \u0925\u093e\u0930\u0932\u094b \u0906\u0928\u0940 \u096f \u0927\u093e\u0902\u0935\u0921\u094d\u092f\u094b \u0915\u0930\u0942\u0928 \u092a\u0930\u0924 \u0917\u0947\u0932\u094b', u'')]
final3=[]
for x, y in devadict.items():
    for j in final2:
    if(x==j):
        final3.append(y)

print final3
#Output: []

----
0B80 ... U+0BFF: Tamil U+0C00 ... U+0C7F: Telugu U+0C80 ... U+0CFF: Kannada U+0D00 ... U+0D7F: Malayalam But in the python documentation there's just about how to declare a string, not how to create it … : Thaana U+07C0 ... U+07FF: NKo U+0800 ... U+083F: Samaritan U+0900 ... U+097F: Devanagari U+0980 ... U+09FF: Bengali U+0A00 ... U+0A7F: Gurmukhi U+0A80 ... U+0AFF: Gujarati U+0B00 ... U+0B7F: Oriya U … 
---
https://docs.microsoft.com/en-us/typography/script-development/devanagari
unicodedata — Unicode Database

This module provides access to the Unicode Character Database (UCD) which defines character properties for all Unicode characters. The data contained in this database is compiled from the UCD version 12.1.0.

The module uses the same names and symbols as defined by Unicode Standard Annex #44, “Unicode Character Database”. It defines the following functions:

unicodedata.lookup(name)

    Look up character by name. If a character with the given name is found, return the corresponding character. If not found, KeyError is raised.

    Changed in version 3.3: Support for name aliases 1 and named sequences 2 has been added.

unicodedata.name(chr[, default])

    Returns the name assigned to the character chr as a string. If no name is defined, default is returned, or, if not given, ValueError is raised.

unicodedata.decimal(chr[, default])

    Returns the decimal value assigned to the character chr as integer. If no such value is defined, default is returned, or, if not given, ValueError is raised.

unicodedata.digit(chr[, default])

    Returns the digit value assigned to the character chr as integer. If no such value is defined, default is returned, or, if not given, ValueError is raised.

unicodedata.numeric(chr[, default])

    Returns the numeric value assigned to the character chr as float. If no such value is defined, default is returned, or, if not given, ValueError is raised.

unicodedata.category(chr)

    Returns the general category assigned to the character chr as string.

unicodedata.bidirectional(chr)

    Returns the bidirectional class assigned to the character chr as string. If no such value is defined, an empty string is returned.

unicodedata.combining(chr)

    Returns the canonical combining class assigned to the character chr as integer. Returns 0 if no combining class is defined.

unicodedata.east_asian_width(chr)

    Returns the east asian width assigned to the character chr as string.

unicodedata.mirrored(chr)

    Returns the mirrored property assigned to the character chr as integer. Returns 1 if the character has been identified as a “mirrored” character in bidirectional text, 0 otherwise.

unicodedata.decomposition(chr)

    Returns the character decomposition mapping assigned to the character chr as string. An empty string is returned in case no such mapping is defined.

unicodedata.normalize(form, unistr)

    Return the normal form form for the Unicode string unistr. Valid values for form are ‘NFC’, ‘NFKC’, ‘NFD’, and ‘NFKD’.

    The Unicode standard defines various normalization forms of a Unicode string, based on the definition of canonical equivalence and compatibility equivalence. In Unicode, several characters can be expressed in various way. For example, the character U+00C7 (LATIN CAPITAL LETTER C WITH CEDILLA) can also be expressed as the sequence U+0043 (LATIN CAPITAL LETTER C) U+0327 (COMBINING CEDILLA).

    For each character, there are two normal forms: normal form C and normal form D. Normal form D (NFD) is also known as canonical decomposition, and translates each character into its decomposed form. Normal form C (NFC) first applies a canonical decomposition, then composes pre-combined characters again.

    In addition to these two forms, there are two additional normal forms based on compatibility equivalence. In Unicode, certain characters are supported which normally would be unified with other characters. For example, U+2160 (ROMAN NUMERAL ONE) is really the same thing as U+0049 (LATIN CAPITAL LETTER I). However, it is supported in Unicode for compatibility with existing character sets (e.g. gb2312).

    The normal form KD (NFKD) will apply the compatibility decomposition, i.e. replace all compatibility characters with their equivalents. The normal form KC (NFKC) first applies the compatibility decomposition, followed by the canonical composition.

    Even if two unicode strings are normalized and look the same to a human reader, if one has combining characters and the other doesn’t, they may not compare equal.

unicodedata.is_normalized(form, unistr)

    Return whether the Unicode string unistr is in the normal form form. Valid values for form are ‘NFC’, ‘NFKC’, ‘NFD’, and ‘NFKD’.

    New in version 3.8.

In addition, the module exposes the following constant:

unicodedata.unidata_version

    The version of the Unicode database used in this module.

unicodedata.ucd_3_2_0

    This is an object that has the same methods as the entire module, but uses the Unicode database version 3.2 instead, for applications that require this specific version of the Unicode database (such as IDNA).

Examples:
>>>

import unicodedata

unicodedata.lookup('LEFT CURLY BRACKET')
'{'

unicodedata.name('/')
'SOLIDUS'

unicodedata.decimal('9')
9

unicodedata.decimal('a')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: not a decimal

unicodedata.category('A')  # 'L'etter, 'u'ppercase
'Lu'

unicodedata.bidirectional('\u0660') # 'A'rabic, 'N'umber
'AN'

Footnotes

1

    http://www.unicode.org/Public/12.1.0/ucd/NameAliases.txt
2

    http://www.unicode.org/Public/12.1.0/ucd/NamedSequences.txt
