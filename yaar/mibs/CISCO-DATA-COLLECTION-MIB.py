# SNMP MIB module (CISCO-DATA-COLLECTION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DATA-COLLECTION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:25 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(SnmpTagValue,) = mibBuilder.importSymbols(
    "SNMP-TARGET-MIB",
    "SnmpTagValue")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso,
 zeroDotZero) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso",
    "zeroDotZero")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 TextualConvention,
 TruthValue,
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "TextualConvention",
    "TruthValue",
    "VariablePointer")


# MODULE-IDENTITY

ciscoDataCollectionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312)
)
if mibBuilder.loadTexts:
    ciscoDataCollectionMIB.setRevisions(
        ("2002-10-30 05:30",)
    )
if mibBuilder.loadTexts:
    ciscoDataCollectionMIB.setLastUpdated("200210300530Z")
if mibBuilder.loadTexts:
    ciscoDataCollectionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDataCollectionMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDataCollectionMIB.setDescription("The MIB module allows a management application to select a set of MIB object instances whose values need to be collected on a periodic basis. The term 'data' in the context of this MIB is used to generically refer to the values of the selected set of object instances. Once the required setup is done, the MIB implementation carries out the following periodic tasks: - collects the required object values into local file-like entities called VFiles (virtual files). - transfers the VFiles to specified locations. - carries out VFile management operations. Some of the key features of this MIB are: a) Allows grouping of MIB objects into groups called data groups. The constraint is that the MIB objects grouped into a data group, need to have the same semantic MIB index. So it is possible to group MIB objects belonging to different MIB tables into a single data group as long as the above constraint is met. For e.g. it is possible to group ifInOctets from ifTable, ifHCInOctets from ifXTable, dot3StatsExcessiveCollisions from dot3StatsTable into a single data group. b) Allows the application to specify a set of instances (of the MIB objects in a data group) whose values need to be collected. c) The required data can be collected for each such data group on a periodic basis into a virtual file (VFile). A VFile is an abstraction of a file. d) The format of the contents of the VFile, can be specified by the application. e) An application can also specify a collection period. A collection period is an interval of time during which data is collected into a VFile. After the collection period ends, the VFile is frozen, and a new VFile is created for storing data. The frozen VFile is then transferred to a specified destination. An application can choose to retain such frozen VFiles on the device for a certain period of time, called the retention period. Data Collection MIB vs Bulkfile MIB *********************************** The data collection MIB can pretty much do what the CISCO-BULK-FILE-MIB (Bulkfile MIB) can do. The 'manual' mode of the Data collection MIB is similar to the way in which the Bulkfile MIB operates. However the data collection MIB is mainly targetted for medium to high-end platforms which have sufficient local storage (volatile or permanent) to store VFiles. Locally storing VFiles, helps minimize loss of data during temporary network outages. If the local store is permament, then the collected data is also available across agent restarts. The data collection MIB has more powerful data selection features than the Bulkfile MIB. It allows grouping of MIB objects from different tables into data groups. It also incorporates a more flexible instance selection mechanism, where the application is not restricted to fetching an entire MIB table. Definitions: ************ Base objects: ************* MIB objects whose values an application needs to collect. Data group: *********** A group of base objects. Can be of 2 types: 'object' and 'table'. An 'object' type data group can consist of only one fully instantiated base object. A 'table' type data group can consist of more than one base objects, each a columnar object in a conceptual table. In addition a 'table' type data group can specify the instances of the base objects whose values need to be collected. In the context of this MIB, collecting data for a data group means fetching the values of the associated base object instances and storing them into VFiles. Virtual File (VFile): ********************* A VFile is a file like entity used to collect data. An agent might choose to implement a VFile as a simple in-memory buffer, or it might choose to use a file in it's filesystem. An application does not really need to know the location of a VFile - the MIB provides mechanisms to transfer the VFile to application specified locations. However if the implementation supports it, the application can specify the location of the VFiles. Current VFile: ************** The VFile into which data is currently being collected. Frozen VFile: ************* A VFile which is no longer used for collecting data. Only frozen VFiles can be transferred to specified destinations. Collection interval: ******************** A collection interval is associated with a VFile. It is the interval of time over which a VFile is used to collect data. This interval of time can be specified by the application. However there are conditions under which a collection interval can be shorter than the specified time. For e.g. a collection interval is prematurely terminated when the maximum size of a VFile is exceeded, or when there is an error condition. Polling period: *************** A polling period is associated with a data group. It determines the frequency at which the base objects of a data group should be fetched and stored into a VFile. Data collection operations: ************************** A generic term used to refer to operations that are carried out while collecting data. These include: - Periodically creating new VFiles for collecting data. - Transferring frozen VFiles either automatically or on demand. - Fetching base object values and storing them into current VFiles, either periodically or on demand. - Deleting frozen VFiles, either periodically or on demand.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CdcCollectionSubtree(TextualConvention, ObjectIdentifier):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The subtree component of a (subtree, list) tuple. The purpose of a tuple is to identify the columns (base objects) in a 'table' type data group. The subtree specifies a single OBJECT IDENTIFIER value such that each object in the set is named by the subtree value appended with a single additional sub-identifier derived from the list component of the tuple. A typical example would be the OBJECT IDENTIFER of the fooEntry construct in a MIB table. e.g. ifEntry."


class CdcCollectionList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )

    if mibBuilder.loadTexts:
        description = "The list component of a (subtree, list) tuple. The purpose of a tuple is to identify the base objects of a 'table' type data group. The subtree specifies a single OBJECT IDENTIFIER value such that each object in the set is named by the subtree value appended with a single additional sub-identifier. The list specifies a set of data items, where the presence of an item in the list indicates that the item is selected as a column of the 'table' type data group; the absence of an item from the list indicates that the item is not selected as a column of the 'table' type data group. Each data item is represented by an integer which when appended (as as additional sub-identifier) to the OBJECT IDENTIFIER value of the subtree identified by the tuple, is the name of an object defining that data item (its description and its syntax). The list is specified as an OCTET STRING in which each data item is represented by a single bit, where data items 1 through 8 are represented by the bits in the first octet, data items 9 through 16 by the bits in the second octet, etc. In each octet, the lowest numbered data item is represented by the most significant bit, and the highest numbered data item by the least significant bit. A data item is present in the list when its bit is set, and absent when its bit is reset. If the length of an OCTET STRING value is too short to represent one or more data items defined in a subtree, then those data items are absent from the set identified by the tuple of that subtree and that OCTET STRING value."


class CdcRowInstanceId(TextualConvention, ObjectIdentifier):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A fragment of a OBJECT IDENTIFIER (OID). It is used to specify the instances of the base objects whose values need to be fetched. To comply with the definition of an OBJECT IDENTIFIER, the first two sub-ids of a CdcRowInstanceId value is {0,0}. "


class CdcUrl(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Represents a string that contains a Uniformed Resource Locator as defined in RFC 1738."


class CdcFileFormat(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cdcBulkASCII", 1),
          ("cdcBulkBinary", 2),
          ("cdcSchemaASCII", 3))
    )

    if mibBuilder.loadTexts:
        description = "The file formats supported are: cdcBulkASCII ASCII format similar to the 'bulkASCII' format of the CISCO-BULK-FILE-MIB. cdcBulkBinary Binary format similar to the 'bulkBinary' format of the CISCO-BULK-FILE-MIB. cdcSchemaASCII Again an ASCII format, but contains parser friendly hints for parsing data values. Format descriptions : --------------------- The below description applies to cdcBulkASCII & cdcBulkBinary and is extracted from CISCO-BULK-FILE-MIB. Some differences are highlighted below: 1) Data for a single data group can be collected more than once into the same VFile (due to periodic polling). Each such instance of a data group, can be treated much like different 'table' types in the CISCO-BULK-FILE-MIB. 2) Every object & table tag contains an additional sysUpTime field. Similarly each row tag contains the value of the sysUpTime when the data for that row was collected. The rest of the description is taken from the CISCO-BULK-FILE-MIB. The file contains two types of fields: tags and data. Tags identify portions of the file and are discussed in detail below. All other information is in data fields. Note: For efficiency and compactness data fields are not tagged with a type. The interpreter of the data must thus know or have access to appropriate MIB syntax descriptions to understand the file. All data fields are positional relative to a tag and every data field has a length prefix. All initial length prefixes are one byte. For any data type the distinguished length value 255 indicates that the data content is null, that is, no data content value was available and there are no additional bytes in the data field. INTEGER data fields include all data that maps to ASN.1 INTEGER, regardless of length and whether signed or unsigned. They have a length prefix value of zero to eight, followed by that many bytes of data, high-order byte first. High order bytes that are all zero are omitted, thus a length of zero indicates a value of zero. For signed numbers, leading bytes of all ones (hex FF) are omitted if the next remaining byte has the high bit on. This implies that the file parser must know the difference between signed and unsigned integers. OCTET STRING values have a length prefix value of zero to two for a subsequent unsigned byte count for the number of bytes in the OCTET STRING itself, which immediately follows the byte count. The byte count can thus range from zero to 65,535. OBJECT IDENTIFIER values have a length of zero to 128, for the number of sub-identifiers. Each subsequent sub-identifier is encoded as an unsigned INTEGER of 0-4 bytes. The bulk binary file layout directly reflects the contents of the cbfDefineFileObjectTable. It has tagged sections corresponding to cbfDefineObjectClass with a few additional tags for utility purposes. A tag is one byte with one of the following values: -2 row -1 prefix 0 reserved 2 table The prefix tag changes the default OID prefix that is assumed to precede all OIDs that are not MIB object data values. The prefix tag may appear anywhere another tag could appear. A prefix tag is followed by one OID data field. The default prefix is 1.3.6.1. A file need not set the prefix to the default value. Note that when changing the prefix, the default portion must be included at the beginning of the new prefix. Typically the prefix will change for each table or group of scalar objects. A table tag is followed by one INTEGER data field whose value is the number of columns in the table (including the sysUpTime column), as implemented by the agent. This is followed by an OID field containing the sysUpTime OID. This is followed by one OID data field for each column. This is the OID for the column minus the prefix and the instance (typically one subidentifier). The OIDs are then followed by one row for each row in the table. A row starts with a row tag, one OID data field containing only the instance portion of the OIDs for the objects in that row and one data field indicating the sysUpTime when the row was sampled. Following this is one data field of appropriate type for each column. The bulk ASCII form mechanically translates bulk binary into human-readable text. The indicator for a null value is '~'. An INTEGER becomes the integer value with a preceding '-' for negative values and no leading zeros. An OCTET STRING becomes the byte values in hexadecimal, lower case, two characters per byte (that is, with leading zeros), no delimiters between bytes. An OBJECT IDENTIFIER becomes the usual dotted decimal form. A tag becomes the tag's name, spelled out fully in lower case, followed by one blank and the data field(s) for the tag, separated by spaces and ending with a carriage return/line feed. All tags are at the beginning of a 'line' that is terminated with a carriage return/line feed that immediately precedes the next tag or the end of file."


class CdcFileXferStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("notStarted", 1),
          ("success", 2),
          ("aborted", 3),
          ("fileOpenFailRemote", 4),
          ("badDomainName", 5),
          ("unreachableIpAddress", 6),
          ("networkFailed", 7),
          ("fileWriteFailed", 8),
          ("authFailed", 9))
    )

    if mibBuilder.loadTexts:
        description = "The status of a file transfer. The different values are given below: notStarted File transfer has not started. success File transfer has successfully completed. aborted File transfer has been aborted. fileOpenFailRemote Remote file could not be opened. badDomainName Bad domain name given in the URL. unreachableIpAddress IP address given in the URL could not be reached. networkFailure Transfer failed due to a network failure. fileWriteFailed A write on the remote file has failed. authFailed Authentication failed. For instance incorrect password in CdcUrl incase of FTP(File Transfer Protocol)."


# MIB Managed Objects in the order of their OIDs

_CiscoDataCollMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDataCollMIBNotifs = _CiscoDataCollMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 0)
)
_CiscoDataCollMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDataCollMIBObjects = _CiscoDataCollMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1)
)
_CdcVFile_ObjectIdentity = ObjectIdentity
cdcVFile = _CdcVFile_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1)
)
_CdcVFilePersistentStorage_Type = TruthValue
_CdcVFilePersistentStorage_Object = MibScalar
cdcVFilePersistentStorage = _CdcVFilePersistentStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 1),
    _CdcVFilePersistentStorage_Type()
)
cdcVFilePersistentStorage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFilePersistentStorage.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFilePersistentStorage.setDescription("This object's value reads 'true', if the agent implementation of this MIB supports placement of VFiles in application specified persistent storage locations. Otherwise the value is 'false'.")


class _CdcVFileMaxSizeHitsLimit_Type(Unsigned32):
    """Custom type cdcVFileMaxSizeHitsLimit based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcVFileMaxSizeHitsLimit_Type.__name__ = "Unsigned32"
_CdcVFileMaxSizeHitsLimit_Object = MibScalar
cdcVFileMaxSizeHitsLimit = _CdcVFileMaxSizeHitsLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 2),
    _CdcVFileMaxSizeHitsLimit_Type()
)
cdcVFileMaxSizeHitsLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdcVFileMaxSizeHitsLimit.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMaxSizeHitsLimit.setDescription("A global limit for the number of consecutive times the maximum VFile size (cdcVFileMaxSize) is exceeded for a given VFile. When this limit is exceeded the offending cdcVFileEntry is moved to the error state (see cdcVFileOperStatus).")
_CdcVFileTable_Object = MibTable
cdcVFileTable = _CdcVFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cdcVFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileTable.setDescription("A table for setting up VFiles for collecting data.")
_CdcVFileEntry_Object = MibTableRow
cdcVFileEntry = _CdcVFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1)
)
cdcVFileEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcVFileIndex"),
)
if mibBuilder.loadTexts:
    cdcVFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileEntry.setDescription("An entry in the cdcVFileTable. Each entry contains application specified configuration that is used to create virtual files (VFile) and start data collection operations. A VFile is used to store data (values of base object instances) as selected by entities called data groups. A data group is defined in cdcDGTable. An entry in this table is said to be 'activated' when the corresponding instances of cdcVFileRowStatus is 'active' AND cdcVFileOperStatus is 'enabled'. The value of sysUpTime.0 when the condition evaluates to 'true' is called the activation time of the entry. The activation time for each entry is maintained internally by the agent.")


class _CdcVFileIndex_Type(Unsigned32):
    """Custom type cdcVFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcVFileIndex_Type.__name__ = "Unsigned32"
_CdcVFileIndex_Object = MibTableColumn
cdcVFileIndex = _CdcVFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 1),
    _CdcVFileIndex_Type()
)
cdcVFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcVFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileIndex.setDescription("An arbitrary integer for uniquely identifying this entry. When creating a row, the application should pick a random number. If the configuration in this entry is persisted across system/agent restarts then the same value of cdcVFileIndex must be assigned to this entry after the restart.")


class _CdcVFileName_Type(DisplayString):
    """Custom type cdcVFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdcVFileName_Type.__name__ = "DisplayString"
_CdcVFileName_Object = MibTableColumn
cdcVFileName = _CdcVFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 2),
    _CdcVFileName_Type()
)
cdcVFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileName.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileName.setDescription("The base-name of the VFiles (created by data collection operations corresponding to this entry) into which data is to be collected. When a VFile is created, it's full name is obtained by the concatentation of a suffix to this value. The suffix will be chosen by the agent such that the VFiles created for this entry have unique names. For e.g. the suffix could be a string representation of the date and time when the VFile was created. If VFiles are to be placed in the agent's local filesystem (provided the agent supports it) then this value should also contain the absolute path of the location as a prefix to the base name. An agent will respond with inconsistentValue to a management set operation which attempts to modify the value of this object to the same value as already held by another instance of cdcVFileName, or wrongValue if the new value is invalid for use as a file name on the local file system (e.g., many file systems do not support white space embedded in file names). This object's value may be modified at any time. However the new name will be used only when the next VFile is created for this entry.")


class _CdcVFileDescription_Type(SnmpAdminString):
    """Custom type cdcVFileDescription based on SnmpAdminString"""
    defaultHexValue = ""


_CdcVFileDescription_Type.__name__ = "SnmpAdminString"
_CdcVFileDescription_Object = MibTableColumn
cdcVFileDescription = _CdcVFileDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 3),
    _CdcVFileDescription_Type()
)
cdcVFileDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileDescription.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileDescription.setDescription("A string that can be used for administrative purposes. This object's value may be modified at any time.")


class _CdcVFileCommand_Type(Integer32):
    """Custom type cdcVFileCommand based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("swapToNewFile", 2),
          ("collectNow", 3))
    )


_CdcVFileCommand_Type.__name__ = "Integer32"
_CdcVFileCommand_Object = MibTableColumn
cdcVFileCommand = _CdcVFileCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 4),
    _CdcVFileCommand_Type()
)
cdcVFileCommand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileCommand.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileCommand.setDescription("An object for controlling collection of data. 'idle' Indicates that no command is in progress. 'swapToNewFile' When written, the current VFile is frozen, and a new VFile is created for collecting data. If the data collection mode is automatic (see cdcVFileCollectMode), then the current collection interval is stopped and a new collection interval is started (see cdcVFileCollectPeriod). 'collectNow' When written, base object values for all associated data groups are fetched and stored into the current VFile. This value can only be written when the collection mode is 'manual' (see cdcVFileCollectMode).")


class _CdcVFileMaxSize_Type(Unsigned32):
    """Custom type cdcVFileMaxSize based on Unsigned32"""
    defaultValue = 50000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(512, 4294967295),
    )


_CdcVFileMaxSize_Type.__name__ = "Unsigned32"
_CdcVFileMaxSize_Object = MibTableColumn
cdcVFileMaxSize = _CdcVFileMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 5),
    _CdcVFileMaxSize_Type()
)
cdcVFileMaxSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMaxSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cdcVFileMaxSize.setDescription("The maximum size of a VFile. The agent maintains an internal counter for each cdcVFileEntry. This counter counts the number of consecutive times the size of a VFile has exceeded the value of this object. When the value of this counter exceeds the value of cdcVFileMaxSizeHitsLimit, this entry is moved to the 'error' state (see cdcVFileOperStatus). However if the value of cdcVFileMaxSizeHitsLimit is not exceeded, then the current VFile is frozen, and a new VFile is created for data collection. If the data collection mode is automatic (see cdcVFileCollectMode), then the current collection interval is stopped and a new collection interval is started. This object's value may be modified at any time. The new size limit MUST be checked against the size of the current VFile at the time of modification, and appropriate action taken.")


class _CdcVFileCurrentSize_Type(Unsigned32):
    """Custom type cdcVFileCurrentSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdcVFileCurrentSize_Type.__name__ = "Unsigned32"
_CdcVFileCurrentSize_Object = MibTableColumn
cdcVFileCurrentSize = _CdcVFileCurrentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 6),
    _CdcVFileCurrentSize_Type()
)
cdcVFileCurrentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileCurrentSize.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileCurrentSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cdcVFileCurrentSize.setDescription("The size of the current VFile.")


class _CdcVFileFormat_Type(CdcFileFormat):
    """Custom type cdcVFileFormat based on CdcFileFormat"""
    defaultValue = 3


_CdcVFileFormat_Type.__name__ = "CdcFileFormat"
_CdcVFileFormat_Object = MibTableColumn
cdcVFileFormat = _CdcVFileFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 7),
    _CdcVFileFormat_Type()
)
cdcVFileFormat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileFormat.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileFormat.setDescription("The format in which data is stored into the current VFile. This object's value cannot be modified while the entry is in the 'activated' state.")


class _CdcVFileCollectMode_Type(Integer32):
    """Custom type cdcVFileCollectMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("auto", 1),
          ("manual", 2))
    )


_CdcVFileCollectMode_Type.__name__ = "Integer32"
_CdcVFileCollectMode_Object = MibTableColumn
cdcVFileCollectMode = _CdcVFileCollectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 8),
    _CdcVFileCollectMode_Type()
)
cdcVFileCollectMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileCollectMode.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileCollectMode.setDescription("Determines the mode of data collection. 'auto' Data is periodically fetched for all data groups associated with this entry. This is done at data group specific periodic intervals (cdcDGPollPeriod). The data thus collected, is formatted and stored into the current VFile. In addition at regular intervals (see cdcVFileCollectPeriod) a new VFile is created to store data, and the current VFile is frozen and transferred. 'manual' Data for all data groups is fetched and collected into the current VFile only when cdcVFileCommand is set to 'collectNow'. This object's value cannot be modified while the entry is in the 'activated' state.")


class _CdcVFileCollectionPeriod_Type(Unsigned32):
    """Custom type cdcVFileCollectionPeriod based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 604800),
    )


_CdcVFileCollectionPeriod_Type.__name__ = "Unsigned32"
_CdcVFileCollectionPeriod_Object = MibTableColumn
cdcVFileCollectionPeriod = _CdcVFileCollectionPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 9),
    _CdcVFileCollectionPeriod_Type()
)
cdcVFileCollectionPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileCollectionPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileCollectionPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcVFileCollectionPeriod.setDescription("Specifies the period of a collection interval. The value of this object is used only when the data collection mode is automatic (see cdcVFileCollectMode). A periodic timer (one per entry) is started when this entry is 'activated'. The time at which this entry is 'activated' is called the 'activation time' for this entry, and is internally maintained by the agent. When this periodic timer expires, the current VFile is frozen and a new VFile is created for data collection. Transfer is then initiated for the frozen VFile. In addition, the internally maintained counter for counting the number of consecutive times the size of a VFile has exceeded the maximum limit, is reset to zero. (See cdcVFileMaxSize) This object's value may be modified at any time, and the new value takes effect immediately. i.e setting a new value can cause the current collection interval to terminate and a new collection interval to start.")


class _CdcVFileRetentionPeriod_Type(Unsigned32):
    """Custom type cdcVFileRetentionPeriod based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CdcVFileRetentionPeriod_Type.__name__ = "Unsigned32"
_CdcVFileRetentionPeriod_Object = MibTableColumn
cdcVFileRetentionPeriod = _CdcVFileRetentionPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 10),
    _CdcVFileRetentionPeriod_Type()
)
cdcVFileRetentionPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileRetentionPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileRetentionPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcVFileRetentionPeriod.setDescription("The time for which a frozen VFile is retained by the agent. When a VFile is frozen, a timer (one per frozen VFile) is started to keep track of the retention period for the VFile. Once this timer expires, the VFile is deleted. Till the expiry of the retention period, information about frozen VFiles is maintained in cdcVFileMgmtTable. This object's value may be modified at any time, however the new value will take effect only for new frozen VFiles.")


class _CdcVFileAdminStatus_Type(Integer32):
    """Custom type cdcVFileAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CdcVFileAdminStatus_Type.__name__ = "Integer32"
_CdcVFileAdminStatus_Object = MibTableColumn
cdcVFileAdminStatus = _CdcVFileAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 11),
    _CdcVFileAdminStatus_Type()
)
cdcVFileAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileAdminStatus.setDescription("A control object to indicate the administratively desired state of data collection for this entry. On setting the value to 'disabled' data collection operations for this entry are stopped, the current VFile is frozen and it's transfer is initiated. Modifying the value of cdcVFileAdminStatus to 'disabled' does not remove or change the current configuration as represented by the active rows in this table.")


class _CdcVFileOperStatus_Type(Integer32):
    """Custom type cdcVFileOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("error", 3))
    )


_CdcVFileOperStatus_Type.__name__ = "Integer32"
_CdcVFileOperStatus_Object = MibTableColumn
cdcVFileOperStatus = _CdcVFileOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 12),
    _CdcVFileOperStatus_Type()
)
cdcVFileOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileOperStatus.setDescription("A status object to indicate the operational state of collection for this entry. When the value of cdcVFileAdminStatus is modified to be 'enabled', the value of this object will change to 'enabled' providing it is possible to begin collecting data. If at any point of time data cannot be collected because of some error, then the value of this object is changed to 'error' and all collection operations stop, as if cdcVFileAdminStatus has been set to 'disabled'. More information about the nature of the error can be obtained by retrieving the value of cdcVFileErrorCode. When the value of cdcVFileAdminStatus is modified to be 'disabled', the value of this object will change to 'disabled' and data collection operations are stopped for this entry.")


class _CdcVFileErrorCode_Type(Integer32):
    """Custom type cdcVFileErrorCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("noError", 1),
          ("otherError", 2),
          ("noSpace", 3),
          ("openError", 4),
          ("tooSmallMaxSize", 5),
          ("tooManyMaxSizeHits", 6),
          ("noResource", 7))
    )


_CdcVFileErrorCode_Type.__name__ = "Integer32"
_CdcVFileErrorCode_Object = MibTableColumn
cdcVFileErrorCode = _CdcVFileErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 13),
    _CdcVFileErrorCode_Type()
)
cdcVFileErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileErrorCode.setDescription("A value indicating the type of error that has occurred during data collection operations for this entry. noError The value is 'noError' when the corresponding value of cdcVFileOperStatus is not 'error'. otherError Any error other than one of the following listed errors. noSpace There is no space left to write into the current VFile. openError Could not open VFile for writing. One possible reason could be the existence of another file by the same name in the agent's filesystem. tooSmallMaxSize Indicates that cdcVFileMaxSize is too small for data collection. The cdcVFileMaxSize configured for this VFile is not sufficient even to hold the data collected in one poll. tooManyMaxSizeHits Indicates that data collection operations are stopped because the value of cdcVFileMaxSizeHitsLimit has been exceeded. noResource Some kind of resource was unavailable while collecting data. For e.g. unavailability of dynamic memory.")


class _CdcVFileCollectionErrorEnable_Type(TruthValue):
    """Custom type cdcVFileCollectionErrorEnable based on TruthValue"""
    defaultValue = 2


_CdcVFileCollectionErrorEnable_Type.__name__ = "TruthValue"
_CdcVFileCollectionErrorEnable_Object = MibTableColumn
cdcVFileCollectionErrorEnable = _CdcVFileCollectionErrorEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 14),
    _CdcVFileCollectionErrorEnable_Type()
)
cdcVFileCollectionErrorEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileCollectionErrorEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileCollectionErrorEnable.setDescription("When set to 'true', cdcVFileCollectionError notification will be sent out in the event of a data collection error.")
_CdcVFileRowStatus_Type = RowStatus
_CdcVFileRowStatus_Object = MibTableColumn
cdcVFileRowStatus = _CdcVFileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 3, 1, 15),
    _CdcVFileRowStatus_Type()
)
cdcVFileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcVFileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileRowStatus.setDescription("The status of this conceptual row. A valid cdcVFileName is only mandatory object for setting this object to 'active'. But collection of data in to active vfile starts only on setting cdcVFileAdminStatus to 'enabled'. Setting this object to 'destroy' stops all data collection operations for this entry, deletes all VFiles and removes this entry from cdcVFileTable.")
_CdcVFileMgmtTable_Object = MibTable
cdcVFileMgmtTable = _CdcVFileMgmtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cdcVFileMgmtTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtTable.setDescription("A table to manage frozen VFiles.")
_CdcVFileMgmtEntry_Object = MibTableRow
cdcVFileMgmtEntry = _CdcVFileMgmtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1)
)
cdcVFileMgmtEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcVFileIndex"),
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtIndex"),
)
if mibBuilder.loadTexts:
    cdcVFileMgmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtEntry.setDescription("An entry in cdcVFileMgmtTable. Each entry corresponds to a frozen VFile. An entry is created in this table, whenever a VFile is frozen. An entry is removed from this table whenever a frozen VFile is deleted either because the retention period elapsed or because it was adminstratively deleted. If the configuration specified in cdcVFileEntry is persisted across system/agent restarts AND the VFiles created as a result of that configuration are persisted across restarts, then this table must be populated with entries corresponding to those persisted VFiles. However any state related to an entry, like time to live etc. need not be maintained across restarts.")


class _CdcVFileMgmtIndex_Type(Unsigned32):
    """Custom type cdcVFileMgmtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcVFileMgmtIndex_Type.__name__ = "Unsigned32"
_CdcVFileMgmtIndex_Object = MibTableColumn
cdcVFileMgmtIndex = _CdcVFileMgmtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 1),
    _CdcVFileMgmtIndex_Type()
)
cdcVFileMgmtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcVFileMgmtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtIndex.setDescription("This value is a running counter starting at 1, generated by the agent so that the combination of cdcVFileIndex and cdcVFileMgmtIndex uniquely identifies a frozen VFile. The deleted file indicies do not get reused. This object's value needs to be unique only across the set of frozen VFiles corresponding to a cdcVFileEntry (identified by cdcVFileIndex).")
_CdcVFileMgmtName_Type = DisplayString
_CdcVFileMgmtName_Object = MibTableColumn
cdcVFileMgmtName = _CdcVFileMgmtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 2),
    _CdcVFileMgmtName_Type()
)
cdcVFileMgmtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileMgmtName.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtName.setDescription("The full name of the VFile. If the VFile is stored as a file in the agent's filesystem, then this value also contains the absolute path of the file.")
_CdcVFileMgmtTimestamp_Type = DateAndTime
_CdcVFileMgmtTimestamp_Object = MibTableColumn
cdcVFileMgmtTimestamp = _CdcVFileMgmtTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 3),
    _CdcVFileMgmtTimestamp_Type()
)
cdcVFileMgmtTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileMgmtTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtTimestamp.setDescription("The timestamp when this VFile was created, in the date-time format.")


class _CdcVFileMgmtTimeToLive_Type(Unsigned32):
    """Custom type cdcVFileMgmtTimeToLive based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CdcVFileMgmtTimeToLive_Type.__name__ = "Unsigned32"
_CdcVFileMgmtTimeToLive_Object = MibTableColumn
cdcVFileMgmtTimeToLive = _CdcVFileMgmtTimeToLive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 4),
    _CdcVFileMgmtTimeToLive_Type()
)
cdcVFileMgmtTimeToLive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileMgmtTimeToLive.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtTimeToLive.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcVFileMgmtTimeToLive.setDescription("The time left before this VFile is deleted (see cdcVFileRetentionPeriod).")


class _CdcVFileMgmtCommand_Type(Integer32):
    """Custom type cdcVFileMgmtCommand based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("delete", 2),
          ("transfer", 3),
          ("abortTransfer", 4))
    )


_CdcVFileMgmtCommand_Type.__name__ = "Integer32"
_CdcVFileMgmtCommand_Object = MibTableColumn
cdcVFileMgmtCommand = _CdcVFileMgmtCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 5),
    _CdcVFileMgmtCommand_Type()
)
cdcVFileMgmtCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdcVFileMgmtCommand.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtCommand.setDescription("A control to manage VFiles. idle This value can be only be read. It indicates that no management action is currently being performed on this VFile. delete This value is only written, and is used to delete the frozen VFile. Writing this value will cause this entry to be removed from this table. transfer This value can be both read and written. When read it means that the VFile is in the process of being transferred. When written, it initiates a transfer for the VFile. abortTransfer This value can only be written, and is used to abort an ongoing transfer.")


class _CdcVFileMgmtXferURL_Type(CdcUrl):
    """Custom type cdcVFileMgmtXferURL based on CdcUrl"""
    defaultValue = OctetString("")


_CdcVFileMgmtXferURL_Type.__name__ = "CdcUrl"
_CdcVFileMgmtXferURL_Object = MibTableColumn
cdcVFileMgmtXferURL = _CdcVFileMgmtXferURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 6),
    _CdcVFileMgmtXferURL_Type()
)
cdcVFileMgmtXferURL.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdcVFileMgmtXferURL.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtXferURL.setDescription("The complete URL of the destination to which this VFile will be transferred in the next attempt. The URL also includes the complete filename of the remote file that will be created. When the default value of this object is retained this VFile will be transferred to the URL specified in cdcFileXferConfPriUrl or cdcFileXferConfSecUrl, as the case may be. However an application can specify a different URL, in which case the VFile will be transferred to this new URL the next time transfer is initiated. This object's value may be modified at any time.")
_CdcVFileMgmtLastXferStatus_Type = CdcFileXferStatus
_CdcVFileMgmtLastXferStatus_Object = MibTableColumn
cdcVFileMgmtLastXferStatus = _CdcVFileMgmtLastXferStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 7),
    _CdcVFileMgmtLastXferStatus_Type()
)
cdcVFileMgmtLastXferStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileMgmtLastXferStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtLastXferStatus.setDescription("Indicates the status of the last completed transfer.")
_CdcVFileMgmtLastXferURL_Type = CdcUrl
_CdcVFileMgmtLastXferURL_Object = MibTableColumn
cdcVFileMgmtLastXferURL = _CdcVFileMgmtLastXferURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 1, 4, 1, 8),
    _CdcVFileMgmtLastXferURL_Type()
)
cdcVFileMgmtLastXferURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdcVFileMgmtLastXferURL.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileMgmtLastXferURL.setDescription("Indicates the URL of the destination to which the last (completed) transfer was initiated.")
_CdcDataGroup_ObjectIdentity = ObjectIdentity
cdcDataGroup = _CdcDataGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2)
)
_CdcDGTable_Object = MibTable
cdcDGTable = _CdcDGTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdcDGTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGTable.setDescription("A table for specifying data groups.")
_CdcDGEntry_Object = MibTableRow
cdcDGEntry = _CdcDGEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1)
)
cdcDGEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcDGIndex"),
)
if mibBuilder.loadTexts:
    cdcDGEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGEntry.setDescription("An entry in this table. Each entry corresponds to a data group. A data group is used to select data that needs to be collected into VFiles. The selection is done by specifying the base objects and their instances for which the values need to be fetched. Data is collected only for those data groups, that have the corresponding instance of cdcDGRowStatus set to 'active'. In order for data to be collected, each data group has to be associated with a cdcVFileEntry (see cdcDGVFileIndex). If the data collection mode of the associated cdcVFileEntry is automatic, then data is fetched and stored into the current VFile of the associated cdcVFileEntry at periodic intervals (cdcDGPollPeriod).")


class _CdcDGIndex_Type(Unsigned32):
    """Custom type cdcDGIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGIndex_Type.__name__ = "Unsigned32"
_CdcDGIndex_Object = MibTableColumn
cdcDGIndex = _CdcDGIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 1),
    _CdcDGIndex_Type()
)
cdcDGIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDGIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGIndex.setDescription("An arbitrary integer used to uniquely identify this entry. When creating an entry, a management application should pick a random number.")


class _CdcDGComment_Type(SnmpAdminString):
    """Custom type cdcDGComment based on SnmpAdminString"""
    defaultHexValue = ""


_CdcDGComment_Type.__name__ = "SnmpAdminString"
_CdcDGComment_Object = MibTableColumn
cdcDGComment = _CdcDGComment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 2),
    _CdcDGComment_Type()
)
cdcDGComment.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGComment.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGComment.setDescription("A descriptive string. This object's value may be modified at any time.")


class _CdcDGType_Type(Integer32):
    """Custom type cdcDGType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("object", 1),
          ("table", 2))
    )


_CdcDGType_Type.__name__ = "Integer32"
_CdcDGType_Object = MibTableColumn
cdcDGType = _CdcDGType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 3),
    _CdcDGType_Type()
)
cdcDGType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGType.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGType.setDescription("Identifies the type of this data group. object Data is a single MIB object. The fully instantiated OID is specified in cdcDGBaseObject. table Data is a logical table. The columns of this table correspond to the base objects specified in cdcDGBaseObjectTable, and the rows correspond to the values of the instances specified in cdcDGInstanceTable. This object's value cannot be modified while the value of cdcDGRowStatus is 'active'.")


class _CdcDGVFileIndex_Type(Unsigned32):
    """Custom type cdcDGVFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGVFileIndex_Type.__name__ = "Unsigned32"
_CdcDGVFileIndex_Object = MibTableColumn
cdcDGVFileIndex = _CdcDGVFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 4),
    _CdcDGVFileIndex_Type()
)
cdcDGVFileIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGVFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGVFileIndex.setDescription("Corresponds to a value of cdcVFileIndex. It is used to associate this data group with a cdcVFileEntry. The values of the base objects for this data group are stored into the current VFile of the associated cdcVFileEntry. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGTargetTag_Type(SnmpTagValue):
    """Custom type cdcDGTargetTag based on SnmpTagValue"""
    defaultHexValue = ""


_CdcDGTargetTag_Type.__name__ = "SnmpTagValue"
_CdcDGTargetTag_Object = MibTableColumn
cdcDGTargetTag = _CdcDGTargetTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 5),
    _CdcDGTargetTag_Type()
)
cdcDGTargetTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGTargetTag.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGTargetTag.setDescription("The tag for the target from which to obtain the data for this data group. A length of 0 indicates the local system. In this case, access to the objects of this data group is under the security credentials of the requester that set cdcDGRowStatus to 'active'. Those credentials are the input parameters for isAccessAllowed from the Architecture for Describing SNMP Management Frameworks. Otherwise a search is carried out for an entry in the snmpTargetAddrTable whose snmpTargetAddrTagList contains the tag specified by the value of this object. The security credentials (snmpTargetParamsEntry) of the first entry that satisfies the above criteria, are passed as input parameters for isAccessAllowed. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGContextName_Type(SnmpAdminString):
    """Custom type cdcDGContextName based on SnmpAdminString"""
    defaultHexValue = ""


_CdcDGContextName_Type.__name__ = "SnmpAdminString"
_CdcDGContextName_Object = MibTableColumn
cdcDGContextName = _CdcDGContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 6),
    _CdcDGContextName_Type()
)
cdcDGContextName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGContextName.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGContextName.setDescription("The management context from which to obtain data for this data group. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGObject_Type(VariablePointer):
    """Custom type cdcDGObject based on VariablePointer"""
    defaultValue = (0, 0)


_CdcDGObject_Type.__name__ = "VariablePointer"
_CdcDGObject_Object = MibTableColumn
cdcDGObject = _CdcDGObject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 7),
    _CdcDGObject_Type()
)
cdcDGObject.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGObject.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGObject.setDescription("The fully instantiated name of the MIB object whose value needs to be fetched. This object's value is used only when cdcDGType is of type 'object'. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGObjectGrpIndex_Type(Unsigned32):
    """Custom type cdcDGObjectGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGObjectGrpIndex_Type.__name__ = "Unsigned32"
_CdcDGObjectGrpIndex_Object = MibTableColumn
cdcDGObjectGrpIndex = _CdcDGObjectGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 8),
    _CdcDGObjectGrpIndex_Type()
)
cdcDGObjectGrpIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGObjectGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGObjectGrpIndex.setDescription("Corresponds to a value of cdcDGBaseObjectGrpIndex, thus identifying a set of entries in cdcDGBaseObjectTable, having this value of cdcDGBaseObjectGrpIndex. This object's value is used only when cdcDGType is of type 'table'. This set of entries in cdcDGBaseObjectTable in turn identifies the set of base objects, that makes up the columns of this 'table' type data group. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGInstGrpIndex_Type(Unsigned32):
    """Custom type cdcDGInstGrpIndex based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdcDGInstGrpIndex_Type.__name__ = "Unsigned32"
_CdcDGInstGrpIndex_Object = MibTableColumn
cdcDGInstGrpIndex = _CdcDGInstGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 9),
    _CdcDGInstGrpIndex_Type()
)
cdcDGInstGrpIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstGrpIndex.setDescription("Corresponds to a value of cdcDGInstanceGrpIndex, thus identifying a set of entries in cdcDGInstanceTable, having this value of cdcDGInstanceGrpIndex. This object's value is used only when cdcDGType is of type 'table'. The set of entries in cdcDGInstanceTable, in turn identifies the set of instances of the base objects, whose values need to fetched. If the value is 0, then all instances of the base objects will be fetched. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGPollPeriod_Type(Unsigned32):
    """Custom type cdcDGPollPeriod based on Unsigned32"""
    defaultValue = 600

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 86400),
    )


_CdcDGPollPeriod_Type.__name__ = "Unsigned32"
_CdcDGPollPeriod_Object = MibTableColumn
cdcDGPollPeriod = _CdcDGPollPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 10),
    _CdcDGPollPeriod_Type()
)
cdcDGPollPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGPollPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGPollPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcDGPollPeriod.setDescription("Specifies the time intervals at which the data should be fetched for this data group. This object's value is used only when the collection mode of the associated cdcVFileEntry is automatic (see cdcVFileCollectMode). A periodic timer is started for this data group when cdcDGRowStatus is set to 'active', provided the associated cdcVFileEntry has already been 'activated', otherwise it is started when the associated cdcVFileEntry is finally activated. The time interval after which the first expiration of this timer should occur, is calculated as follows: (value of sysUpTime.0) + (value of cdcPollPeriod for this entry - (value of sysUpTime.0 - VFile activation time for the associated cdcVFileEntry) % cdcPollPeriod) Subsequent expirations of the periodic timer can occur as per the value specified in cdcDGPollPeriod. This helps in synchronizing periodic polling of the data groups with respect to the VFile activation time. This object's value may be modified at any time, and the change must take effect immediately. i.e. if the periodic timer has been started, it's expiry time may need to be re-adjusted.")
_CdcDGRowStatus_Type = RowStatus
_CdcDGRowStatus_Object = MibTableColumn
cdcDGRowStatus = _CdcDGRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 1, 1, 11),
    _CdcDGRowStatus_Type()
)
cdcDGRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGRowStatus.setDescription("The status of this conceptual row. This object cannot be set to 'active' until values have been assigned to cdcDGVFileIndex & cdcDGColGrpIndex.")
_CdcDGBaseObjectTable_Object = MibTable
cdcDGBaseObjectTable = _CdcDGBaseObjectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdcDGBaseObjectTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectTable.setDescription("A table specifying the base objects of a 'table' type data group.")
_CdcDGBaseObjectEntry_Object = MibTableRow
cdcDGBaseObjectEntry = _CdcDGBaseObjectEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1)
)
cdcDGBaseObjectEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcDGBaseObjectGrpIndex"),
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcDGBaseObjectIndex"),
)
if mibBuilder.loadTexts:
    cdcDGBaseObjectEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectEntry.setDescription("An individual entry in this table. Each entry is a {subtree, list} tuple. Each tuple identifies a set of base objects for the associated data group.")


class _CdcDGBaseObjectGrpIndex_Type(Unsigned32):
    """Custom type cdcDGBaseObjectGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGBaseObjectGrpIndex_Type.__name__ = "Unsigned32"
_CdcDGBaseObjectGrpIndex_Object = MibTableColumn
cdcDGBaseObjectGrpIndex = _CdcDGBaseObjectGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1, 1),
    _CdcDGBaseObjectGrpIndex_Type()
)
cdcDGBaseObjectGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDGBaseObjectGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectGrpIndex.setDescription("This object's value when combined with the value of cdcDGBaseObjectIndex uniquely identifies an entry in this table. An application must use the same value (can be randomly picked) for this object while creating a group of entries that collectively identifies the set of base objects for a data group.")


class _CdcDGBaseObjectIndex_Type(Unsigned32):
    """Custom type cdcDGBaseObjectIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGBaseObjectIndex_Type.__name__ = "Unsigned32"
_CdcDGBaseObjectIndex_Object = MibTableColumn
cdcDGBaseObjectIndex = _CdcDGBaseObjectIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1, 2),
    _CdcDGBaseObjectIndex_Type()
)
cdcDGBaseObjectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDGBaseObjectIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectIndex.setDescription("This object's value when combined with the value of cdcDGBaseObjectGrpIndex uniquely identifies an entry in this table. A managment application can assign incremental values starting from one, when creating each entry in a group of entries (as identified by the value of cdcDGBaseObjectGrpIndex).")
_CdcDGBaseObjectSubtree_Type = CdcCollectionSubtree
_CdcDGBaseObjectSubtree_Object = MibTableColumn
cdcDGBaseObjectSubtree = _CdcDGBaseObjectSubtree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1, 3),
    _CdcDGBaseObjectSubtree_Type()
)
cdcDGBaseObjectSubtree.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGBaseObjectSubtree.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectSubtree.setDescription("The subtree component of a {subtree, list} tuple. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")
_CdcDGBaseObjectList_Type = CdcCollectionList
_CdcDGBaseObjectList_Object = MibTableColumn
cdcDGBaseObjectList = _CdcDGBaseObjectList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1, 4),
    _CdcDGBaseObjectList_Type()
)
cdcDGBaseObjectList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGBaseObjectList.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectList.setDescription("The list component of a {subtree, list} tuple. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")
_CdcDGBaseObjectRowStatus_Type = RowStatus
_CdcDGBaseObjectRowStatus_Object = MibTableColumn
cdcDGBaseObjectRowStatus = _CdcDGBaseObjectRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 2, 1, 5),
    _CdcDGBaseObjectRowStatus_Type()
)
cdcDGBaseObjectRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGBaseObjectRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGBaseObjectRowStatus.setDescription("The status of this conceptual row. This object cannot be set to 'active' until values have been assigned to cdcDGBaseObjectSubtree & cdcDGBaseObjectList.")
_CdcDGInstanceTable_Object = MibTable
cdcDGInstanceTable = _CdcDGInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cdcDGInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceTable.setDescription("Identifies the instances of the base objects that need to be fetched for a 'table' type data group. The agent is not responsible for verifying that the instances specified for a data group do not overlap.")
_CdcDGInstanceEntry_Object = MibTableRow
cdcDGInstanceEntry = _CdcDGInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1)
)
cdcDGInstanceEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceGrpIndex"),
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceIndex"),
)
if mibBuilder.loadTexts:
    cdcDGInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceEntry.setDescription("An entry in this table. Each entry identifies one or more instances of the base objects that need to be fetched. An instance is represented by an OID fragment.")


class _CdcDGInstanceGrpIndex_Type(Unsigned32):
    """Custom type cdcDGInstanceGrpIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGInstanceGrpIndex_Type.__name__ = "Unsigned32"
_CdcDGInstanceGrpIndex_Object = MibTableColumn
cdcDGInstanceGrpIndex = _CdcDGInstanceGrpIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 1),
    _CdcDGInstanceGrpIndex_Type()
)
cdcDGInstanceGrpIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDGInstanceGrpIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceGrpIndex.setDescription("This object's value when combined with the value of cdcDGInstanceIndex uniquely identifies an entry in this table. An application must use the same value (can be randomly picked) for this object while creating a group of entries that collectively identifies the set of instances for a data group.")


class _CdcDGInstanceIndex_Type(Unsigned32):
    """Custom type cdcDGInstanceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdcDGInstanceIndex_Type.__name__ = "Unsigned32"
_CdcDGInstanceIndex_Object = MibTableColumn
cdcDGInstanceIndex = _CdcDGInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 2),
    _CdcDGInstanceIndex_Type()
)
cdcDGInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdcDGInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceIndex.setDescription("This object's value when combined with the value of cdcDGInstanceGrpIndex uniquely identifies an entry in this table. A managment application can assign incremental values starting from one, when creating each entry within a group of entries (as identified by the value of cdcDGInstanceGrpIndex).")


class _CdcDGInstanceType_Type(Integer32):
    """Custom type cdcDGInstanceType based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("individual", 1),
          ("range", 2),
          ("repititions", 3),
          ("subTree", 4),
          ("other", 5))
    )


_CdcDGInstanceType_Type.__name__ = "Integer32"
_CdcDGInstanceType_Object = MibTableColumn
cdcDGInstanceType = _CdcDGInstanceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 3),
    _CdcDGInstanceType_Type()
)
cdcDGInstanceType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceType.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceType.setDescription("Specifies the way in which the instances are to be used while collecting data. individual The value of cdcDGInstanceOid is appended to each base object of the associated data group, thus giving the exact instance of the objects to be collected. range The value of cdcDGInstanceOid is appended to each base object in the associated data group, thus giving the starting object instance of the range. The value of cdcDGInstanceEndOid is appended to to each base object in the associated data group, thus giving the last object instances of the range. repititions The value of cdcDGInstanceOid is appended to each base object in the associated data group, thus giving the first object instance of the next 'n' instances that need to be collected. The value of 'n' is set in cdcDGInstanceNumRepititions. subTree The value of cdcDGInstanceOid is appended to each base object in the associated data group, thus identifying the OBJECT IDENTFIFIER sub-tree, whose leaf instances need to be collected. other The value of cdcDGInstanceOtherPtr points to a row (in another MIB table) that contains MIB specific instance selection criteria. A MIB defined for such purposes should describe the selection criteria. This object's value cannot be modified while the value of cdcDGInstanceStatus is 'active'.")


class _CdcDGInstanceOid_Type(CdcRowInstanceId):
    """Custom type cdcDGInstanceOid based on CdcRowInstanceId"""
    defaultValue = (0, 0)


_CdcDGInstanceOid_Type.__name__ = "CdcRowInstanceId"
_CdcDGInstanceOid_Object = MibTableColumn
cdcDGInstanceOid = _CdcDGInstanceOid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 4),
    _CdcDGInstanceOid_Type()
)
cdcDGInstanceOid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceOid.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceOid.setDescription("Contains the OBJECT IDENTIFIER fragment that identifies the instances of the base objects that need to be collected. If cdcDGInstanceType is 'individual' then this value should be the OID fragment that, when appended to each base MIB object gives the fully instantiated OID to be fetched. If cdcDGInstanceType is 'range' then this value should be the OID fragment that, when appended to each base MIB object gives the start of a range of object instances that needs to be fetched. If cdcDGInstanceType is 'subTree' then this value should be the OID fragment that, when appended to each base MIB gives the sub-tree under which all leaf object instances need to be fetched. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGInstanceOidEnd_Type(CdcRowInstanceId):
    """Custom type cdcDGInstanceOidEnd based on CdcRowInstanceId"""
    defaultValue = (0, 0)


_CdcDGInstanceOidEnd_Type.__name__ = "CdcRowInstanceId"
_CdcDGInstanceOidEnd_Object = MibTableColumn
cdcDGInstanceOidEnd = _CdcDGInstanceOidEnd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 5),
    _CdcDGInstanceOidEnd_Type()
)
cdcDGInstanceOidEnd.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceOidEnd.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceOidEnd.setDescription("Contains the OID fragment that, when appended to each base object gives the end of the range of object instances that needs to be fetched. This value is used only when the value of cdcDGInstanceType is of type 'range'. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGInstanceNumRepititions_Type(Unsigned32):
    """Custom type cdcDGInstanceNumRepititions based on Unsigned32"""
    defaultValue = 1


_CdcDGInstanceNumRepititions_Type.__name__ = "Unsigned32"
_CdcDGInstanceNumRepititions_Object = MibTableColumn
cdcDGInstanceNumRepititions = _CdcDGInstanceNumRepititions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 6),
    _CdcDGInstanceNumRepititions_Type()
)
cdcDGInstanceNumRepititions.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceNumRepititions.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceNumRepititions.setDescription("Specifies the number of lexicographically consecutive object instances to fetch. This value is used only when the value of cdcDGInstanceType is of type 'repititions'. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")


class _CdcDGInstanceOtherPtr_Type(RowPointer):
    """Custom type cdcDGInstanceOtherPtr based on RowPointer"""
    defaultValue = (0, 0)


_CdcDGInstanceOtherPtr_Type.__name__ = "RowPointer"
_CdcDGInstanceOtherPtr_Object = MibTableColumn
cdcDGInstanceOtherPtr = _CdcDGInstanceOtherPtr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 7),
    _CdcDGInstanceOtherPtr_Type()
)
cdcDGInstanceOtherPtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceOtherPtr.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceOtherPtr.setDescription("Contains a pointer to a row in another MIB table that contains MIB specific criteria for selecting instances. This value is used only when the value of cdcDGInstanceType is of type 'other'. This object's value may be modified at any time. The change takes effect the next time data is fetched for this data group.")
_CdcDGInstanceRowStatus_Type = RowStatus
_CdcDGInstanceRowStatus_Object = MibTableColumn
cdcDGInstanceRowStatus = _CdcDGInstanceRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 2, 3, 1, 8),
    _CdcDGInstanceRowStatus_Type()
)
cdcDGInstanceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcDGInstanceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdcDGInstanceRowStatus.setDescription("The status of this conceptual row.")
_CdcFileXfer_ObjectIdentity = ObjectIdentity
cdcFileXfer = _CdcFileXfer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3)
)
_CdcFileXferConfTable_Object = MibTable
cdcFileXferConfTable = _CdcFileXferConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cdcFileXferConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfTable.setDescription("A table for configuring file transfer operations.")
_CdcFileXferConfEntry_Object = MibTableRow
cdcFileXferConfEntry = _CdcFileXferConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1)
)
cdcFileXferConfEntry.setIndexNames(
    (0, "CISCO-DATA-COLLECTION-MIB", "cdcVFileIndex"),
)
if mibBuilder.loadTexts:
    cdcFileXferConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfEntry.setDescription("An individual entry in the cdcFileXferConfTable. Each entry identifies a primary and an optional secondary destination. An entry is automatically created in this table, whenever an entry is created in the cdcVFileTable. The application needs to specify the URLs of the destination to which frozen VFiles are transferred. When a VFile is frozen, transfer will be first initiated to the primary destination, if the transfer fails, then transfer is initiated to the secondary destination. If this too fails, then the cycle is repeated again after a specified time period (value of cdcFileXferConfRetryPeriod) elapses.")
_CdcFileXferConfPriUrl_Type = CdcUrl
_CdcFileXferConfPriUrl_Object = MibTableColumn
cdcFileXferConfPriUrl = _CdcFileXferConfPriUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 1),
    _CdcFileXferConfPriUrl_Type()
)
cdcFileXferConfPriUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfPriUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfPriUrl.setDescription("The URL which specifies the primary destination to which the file has to be transferred. The URL should contain the base-name of the remote file, the suffix will be carried over from the name of the VFile being tranferred, and will be automatically appended by the agent. This object's value may be modified at any time.")
_CdcFileXferConfSecUrl_Type = CdcUrl
_CdcFileXferConfSecUrl_Object = MibTableColumn
cdcFileXferConfSecUrl = _CdcFileXferConfSecUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 2),
    _CdcFileXferConfSecUrl_Type()
)
cdcFileXferConfSecUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfSecUrl.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfSecUrl.setDescription("The URL which specifies the secondary destination to which the file has to be transferred if the transfer to the primary destination fails. Failure occurs when the file cannot be transferred in it's entirety to the specified destination for some reason. Some common reasons for such failures are listed out in CdcFileXferStatus. The specified URL should contain the base-name of the remote file, the suffix will be carried over from the name of the VFile being tranferred, and will be automatically appended by the agent. This object's value may be modified at any time.")


class _CdcFileXferConfRetryPeriod_Type(Unsigned32):
    """Custom type cdcFileXferConfRetryPeriod based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CdcFileXferConfRetryPeriod_Type.__name__ = "Unsigned32"
_CdcFileXferConfRetryPeriod_Object = MibTableColumn
cdcFileXferConfRetryPeriod = _CdcFileXferConfRetryPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 3),
    _CdcFileXferConfRetryPeriod_Type()
)
cdcFileXferConfRetryPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryPeriod.setDescription("Specifies the time interval after which transfer has to be retried. Transfer needs to be retried only if in a previous attempt the file could not be successfully transferred to either the primary destination or the secondary destination. This object's value may be modified at any time.")


class _CdcFileXferConfRetryCount_Type(Unsigned32):
    """Custom type cdcFileXferConfRetryCount based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_CdcFileXferConfRetryCount_Type.__name__ = "Unsigned32"
_CdcFileXferConfRetryCount_Object = MibTableColumn
cdcFileXferConfRetryCount = _CdcFileXferConfRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 4),
    _CdcFileXferConfRetryCount_Type()
)
cdcFileXferConfRetryCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryCount.setUnits("seconds")
if mibBuilder.loadTexts:
    cdcFileXferConfRetryCount.setDescription("Maximum number of times, transfer has to be retried. If the retry count exceeds this value, then no further attempts will be made. This object's value may be modified at any time.")


class _CdcFileXferConfSuccessEnable_Type(TruthValue):
    """Custom type cdcFileXferConfSuccessEnable based on TruthValue"""
    defaultValue = 2


_CdcFileXferConfSuccessEnable_Type.__name__ = "TruthValue"
_CdcFileXferConfSuccessEnable_Object = MibTableColumn
cdcFileXferConfSuccessEnable = _CdcFileXferConfSuccessEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 5),
    _CdcFileXferConfSuccessEnable_Type()
)
cdcFileXferConfSuccessEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfSuccessEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfSuccessEnable.setDescription("When set to 'true', cdcFileXferComplete notification will be sent out in the event of a successful file transfer.")


class _CdcFileXferConfFailureEnable_Type(TruthValue):
    """Custom type cdcFileXferConfFailureEnable based on TruthValue"""
    defaultValue = 1


_CdcFileXferConfFailureEnable_Type.__name__ = "TruthValue"
_CdcFileXferConfFailureEnable_Object = MibTableColumn
cdcFileXferConfFailureEnable = _CdcFileXferConfFailureEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 1, 3, 1, 1, 6),
    _CdcFileXferConfFailureEnable_Type()
)
cdcFileXferConfFailureEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdcFileXferConfFailureEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferConfFailureEnable.setDescription("When set to 'true', cdcFileXferComplete notification will be sent out in the event of a file transfer failure.")
_CiscoDataCollMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDataCollMIBConformance = _CiscoDataCollMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2)
)
_CiscoDataCollMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDataCollMIBCompliances = _CiscoDataCollMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 1)
)
_CiscoDataCollMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDataCollMIBGroups = _CiscoDataCollMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 2)
)

# Managed Objects groups

cdcVFileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 2, 1)
)
cdcVFileGroup.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcVFilePersistentStorage"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMaxSizeHitsLimit"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileName"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileDescription"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileCommand"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMaxSize"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileCurrentSize"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileFormat"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileCollectMode"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileCollectionPeriod"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileRetentionPeriod"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileAdminStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileOperStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileErrorCode"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileRowStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtName"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtTimestamp"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtTimeToLive"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtCommand"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtXferURL"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtLastXferStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtLastXferURL"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileCollectionErrorEnable"))
)
if mibBuilder.loadTexts:
    cdcVFileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdcVFileGroup.setDescription("Objects related to VFiles.")

cdcDataSelectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 2, 2)
)
cdcDataSelectionGroup.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcDGComment"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGType"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGVFileIndex"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGTargetTag"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGContextName"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGObject"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGObjectGrpIndex"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstGrpIndex"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGPollPeriod"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGRowStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGBaseObjectSubtree"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGBaseObjectList"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGBaseObjectRowStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceType"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceOid"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceOidEnd"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceNumRepititions"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceOtherPtr"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDGInstanceRowStatus"))
)
if mibBuilder.loadTexts:
    cdcDataSelectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdcDataSelectionGroup.setDescription("Objects related to data selection.")

cdcFileXferGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 2, 3)
)
cdcFileXferGroup.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfPriUrl"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfSecUrl"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfRetryPeriod"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfRetryCount"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfSuccessEnable"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferConfFailureEnable"))
)
if mibBuilder.loadTexts:
    cdcFileXferGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdcFileXferGroup.setDescription("Objects related to file transfer.")


# Notification objects

cdcVFileCollectionError = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 0, 1)
)
cdcVFileCollectionError.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcVFileName"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileErrorCode"))
)
if mibBuilder.loadTexts:
    cdcVFileCollectionError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdcVFileCollectionError.setDescription("Notification that data collection operations for a cdcVFileEntry has encountered an error. The cdcVFileEntry is identified by the instance portion of cdcVFileName. The error code is available as the value of the cdcVFileErrorCode variable.")

cdcFileXferComplete = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 0, 2)
)
cdcFileXferComplete.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtLastXferStatus"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcVFileMgmtLastXferURL"))
)
if mibBuilder.loadTexts:
    cdcFileXferComplete.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdcFileXferComplete.setDescription("Notification that file transfer to the destination specified by the cdcVFileMgmtLastXferURL variable, has completed with the status specified by the cdcVFileMgmtLastXferStatus variable.")


# Notifications groups

cdcNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 2, 4)
)
cdcNotificationGroup.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcVFileCollectionError"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferComplete"))
)
if mibBuilder.loadTexts:
    cdcNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdcNotificationGroup.setDescription("Collection of Notifications to inform errors occurred in data collection and status of file transfer operation.")


# Agent capabilities


# Module compliance

ciscoDataCollMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 312, 2, 1, 1)
)
ciscoDataCollMIBCompliance.setObjects(
      *(("CISCO-DATA-COLLECTION-MIB", "cdcVFileGroup"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcDataSelectionGroup"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcFileXferGroup"),
        ("CISCO-DATA-COLLECTION-MIB", "cdcNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoDataCollMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDataCollMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Data Collection MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DATA-COLLECTION-MIB",
    **{"CdcCollectionSubtree": CdcCollectionSubtree,
       "CdcCollectionList": CdcCollectionList,
       "CdcRowInstanceId": CdcRowInstanceId,
       "CdcUrl": CdcUrl,
       "CdcFileFormat": CdcFileFormat,
       "CdcFileXferStatus": CdcFileXferStatus,
       "ciscoDataCollectionMIB": ciscoDataCollectionMIB,
       "ciscoDataCollMIBNotifs": ciscoDataCollMIBNotifs,
       "cdcVFileCollectionError": cdcVFileCollectionError,
       "cdcFileXferComplete": cdcFileXferComplete,
       "ciscoDataCollMIBObjects": ciscoDataCollMIBObjects,
       "cdcVFile": cdcVFile,
       "cdcVFilePersistentStorage": cdcVFilePersistentStorage,
       "cdcVFileMaxSizeHitsLimit": cdcVFileMaxSizeHitsLimit,
       "cdcVFileTable": cdcVFileTable,
       "cdcVFileEntry": cdcVFileEntry,
       "cdcVFileIndex": cdcVFileIndex,
       "cdcVFileName": cdcVFileName,
       "cdcVFileDescription": cdcVFileDescription,
       "cdcVFileCommand": cdcVFileCommand,
       "cdcVFileMaxSize": cdcVFileMaxSize,
       "cdcVFileCurrentSize": cdcVFileCurrentSize,
       "cdcVFileFormat": cdcVFileFormat,
       "cdcVFileCollectMode": cdcVFileCollectMode,
       "cdcVFileCollectionPeriod": cdcVFileCollectionPeriod,
       "cdcVFileRetentionPeriod": cdcVFileRetentionPeriod,
       "cdcVFileAdminStatus": cdcVFileAdminStatus,
       "cdcVFileOperStatus": cdcVFileOperStatus,
       "cdcVFileErrorCode": cdcVFileErrorCode,
       "cdcVFileCollectionErrorEnable": cdcVFileCollectionErrorEnable,
       "cdcVFileRowStatus": cdcVFileRowStatus,
       "cdcVFileMgmtTable": cdcVFileMgmtTable,
       "cdcVFileMgmtEntry": cdcVFileMgmtEntry,
       "cdcVFileMgmtIndex": cdcVFileMgmtIndex,
       "cdcVFileMgmtName": cdcVFileMgmtName,
       "cdcVFileMgmtTimestamp": cdcVFileMgmtTimestamp,
       "cdcVFileMgmtTimeToLive": cdcVFileMgmtTimeToLive,
       "cdcVFileMgmtCommand": cdcVFileMgmtCommand,
       "cdcVFileMgmtXferURL": cdcVFileMgmtXferURL,
       "cdcVFileMgmtLastXferStatus": cdcVFileMgmtLastXferStatus,
       "cdcVFileMgmtLastXferURL": cdcVFileMgmtLastXferURL,
       "cdcDataGroup": cdcDataGroup,
       "cdcDGTable": cdcDGTable,
       "cdcDGEntry": cdcDGEntry,
       "cdcDGIndex": cdcDGIndex,
       "cdcDGComment": cdcDGComment,
       "cdcDGType": cdcDGType,
       "cdcDGVFileIndex": cdcDGVFileIndex,
       "cdcDGTargetTag": cdcDGTargetTag,
       "cdcDGContextName": cdcDGContextName,
       "cdcDGObject": cdcDGObject,
       "cdcDGObjectGrpIndex": cdcDGObjectGrpIndex,
       "cdcDGInstGrpIndex": cdcDGInstGrpIndex,
       "cdcDGPollPeriod": cdcDGPollPeriod,
       "cdcDGRowStatus": cdcDGRowStatus,
       "cdcDGBaseObjectTable": cdcDGBaseObjectTable,
       "cdcDGBaseObjectEntry": cdcDGBaseObjectEntry,
       "cdcDGBaseObjectGrpIndex": cdcDGBaseObjectGrpIndex,
       "cdcDGBaseObjectIndex": cdcDGBaseObjectIndex,
       "cdcDGBaseObjectSubtree": cdcDGBaseObjectSubtree,
       "cdcDGBaseObjectList": cdcDGBaseObjectList,
       "cdcDGBaseObjectRowStatus": cdcDGBaseObjectRowStatus,
       "cdcDGInstanceTable": cdcDGInstanceTable,
       "cdcDGInstanceEntry": cdcDGInstanceEntry,
       "cdcDGInstanceGrpIndex": cdcDGInstanceGrpIndex,
       "cdcDGInstanceIndex": cdcDGInstanceIndex,
       "cdcDGInstanceType": cdcDGInstanceType,
       "cdcDGInstanceOid": cdcDGInstanceOid,
       "cdcDGInstanceOidEnd": cdcDGInstanceOidEnd,
       "cdcDGInstanceNumRepititions": cdcDGInstanceNumRepititions,
       "cdcDGInstanceOtherPtr": cdcDGInstanceOtherPtr,
       "cdcDGInstanceRowStatus": cdcDGInstanceRowStatus,
       "cdcFileXfer": cdcFileXfer,
       "cdcFileXferConfTable": cdcFileXferConfTable,
       "cdcFileXferConfEntry": cdcFileXferConfEntry,
       "cdcFileXferConfPriUrl": cdcFileXferConfPriUrl,
       "cdcFileXferConfSecUrl": cdcFileXferConfSecUrl,
       "cdcFileXferConfRetryPeriod": cdcFileXferConfRetryPeriod,
       "cdcFileXferConfRetryCount": cdcFileXferConfRetryCount,
       "cdcFileXferConfSuccessEnable": cdcFileXferConfSuccessEnable,
       "cdcFileXferConfFailureEnable": cdcFileXferConfFailureEnable,
       "ciscoDataCollMIBConformance": ciscoDataCollMIBConformance,
       "ciscoDataCollMIBCompliances": ciscoDataCollMIBCompliances,
       "ciscoDataCollMIBCompliance": ciscoDataCollMIBCompliance,
       "ciscoDataCollMIBGroups": ciscoDataCollMIBGroups,
       "cdcVFileGroup": cdcVFileGroup,
       "cdcDataSelectionGroup": cdcDataSelectionGroup,
       "cdcFileXferGroup": cdcFileXferGroup,
       "cdcNotificationGroup": cdcNotificationGroup}
)
