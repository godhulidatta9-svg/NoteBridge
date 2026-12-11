export interface FacultyMember {
  id: string;
  name: string;
  designation: string;
  department: 'CSE' | 'Mathematics';
  isHead?: boolean;
  onStudyLeave?: boolean;
  email: string[];
  phone?: string;
  mobile?: string[];
}

export const COURSE_SECTIONS = ['A', 'B', 'C', 'D', 'E'] as const;
export const ACADEMIC_SESSIONS = ['Spring', 'Fall'] as const;
export const SESSION_YEARS = [2026, 2025, 2024, 2023, 2022, 2021, 2020, 2019, 2018] as const;

/**
 * Faculty Members of the Department of Computer Science and Engineering (CSE),
 * North Western University (NWU), Khulna.
 * Source: https://www.nwu.ac.bd/faculty_member_cse.php
 */
export const CSE_FACULTY_MEMBERS: FacultyMember[] = [
  {
    id: 'm-raihan',
    name: 'M. Raihan',
    designation: 'Assistant Professor & Head',
    department: 'CSE',
    isHead: true,
    email: ['rianku11@gmail.com', 'mraihan@nwu.ac.bd', 'head.cse@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 121',
    mobile: ['+880-1841724707', '+880-1714070902'],
  },
  {
    id: 'dr-md-inzamam-ul-hossain',
    name: 'Dr. Md. Inzamam-Ul-Hossain',
    designation: 'Associate Professor',
    department: 'CSE',
    email: ['cse.inzamam@gmail.com', 'inzamam@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1920440044'],
  },
  {
    id: 'tajul-islam',
    name: 'Tajul Islam',
    designation: 'Assistant Professor',
    department: 'CSE',
    email: ['tajulkuet09@gmail.com', 'amtajul@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1952303940'],
  },
  {
    id: 'md-mahedi-hasan',
    name: 'Md. Mahedi Hasan',
    designation: 'Assistant Professor',
    department: 'CSE',
    email: ['mdmahedihasan76@gmail.com', 'smahedi@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1714615916'],
  },
  {
    id: 'nagib-mahfuz',
    name: 'Nagib Mahfuz',
    designation: 'Assistant Professor',
    department: 'CSE',
    email: ['ren3336@gmail.com', 'n.mahfuz@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1764699589'],
  },
  {
    id: 'nurzahan-akter-joly',
    name: 'Nurzahan Akter Joly',
    designation: 'Assistant Professor',
    department: 'CSE',
    email: ['jahanjolly.kucse11@gmail.com', 'jahanjolly@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 108',
    mobile: ['+880-1912084444'],
  },
  {
    id: 'abu-naim-khan',
    name: 'Abu Naim Khan',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['naim.cse15cuet@gmail.com', 'naim@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1715505818'],
  },
  {
    id: 'sharmina-al-azad',
    name: 'Sharmina Al-Azad',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['sharminaazad.17@gmail.com', 'sharmina@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 108',
    mobile: ['+880-1521570095'],
  },
  {
    id: 'jannatul-ferdous',
    name: 'Jannatul Ferdous',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['aroni1815@cseku.ac.bd', 'aroni@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 108',
    mobile: ['+880-1780786361'],
  },
  {
    id: 'nusrat-jahan-urme',
    name: 'Nusrat Jahan Urme',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['urme1915@cseku.ac.bd', 'nusraturme@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1725260407'],
  },
  {
    id: 'moniruzzaman',
    name: 'Moniruzzaman',
    designation: 'Lecturer (On Study Leave)',
    department: 'CSE',
    onStudyLeave: true,
    email: ['moniruzzaman1928@gmail.com', 'moniruzzaman@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1762052126'],
  },
  {
    id: 'istyaque-ahammed',
    name: 'Istyaque Ahammed',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['istyaque2040@cseku.ac.bd', 'istyaque@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1968-291189'],
  },
  {
    id: 'swapnil-pranta-mistry',
    name: 'Swapnil Pranta Mistry',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['pranto2004@cseku.ac.bd', 'swapnil@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1992-223592'],
  },
  {
    id: 'sumaiya-jannati',
    name: 'Sumaiya Jannati',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['sumaiya2007@cseku.ac.bd', 'sumaiya@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 108',
    mobile: ['+880-1996666834'],
  },
  {
    id: 'md-mahmudul-hasan',
    name: 'Md. Mahmudul Hasan',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['mahmudul2029@cseku.ac.bd', 'mahmudul@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1827202781'],
  },
  {
    id: 'shahida-islam-mou',
    name: 'Shahida Islam Mou',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['mou.cse.nwu@gmail.com', 'mou@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 108',
    mobile: ['+880-1329597779'],
  },
  {
    id: 'tahsin-ahmed-chowdhury',
    name: 'Tahsin Ahmed Chowdhury',
    designation: 'Lecturer',
    department: 'CSE',
    email: ['tahsinchowdhury14@gmail.com', 'tahsin@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 105',
    mobile: ['+880-1750133457'],
  },
  {
    id: 'md-asaduzzaman',
    name: 'Md. Asaduzzaman',
    designation: 'Associate Professor',
    department: 'Mathematics',
    email: ['spandan.ku@gmail.com', 'asad.zaman@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 119',
    mobile: ['+880-1734638383'],
  },
  {
    id: 'mahamudul-hassan-milon',
    name: 'Mahamudul Hassan Milon',
    designation: 'Assistant Professor',
    department: 'Mathematics',
    email: ['mahamudulmilon@yahoo.com', 'mahamudulmilon@nwu.ac.bd'],
    phone: '+880-2477-730596 Ext: 119',
    mobile: ['+880-1719684520'],
  },
];
