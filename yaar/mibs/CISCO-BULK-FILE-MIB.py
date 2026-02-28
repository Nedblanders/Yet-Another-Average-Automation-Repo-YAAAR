# SNMP MIB module (CISCO-BULK-FILE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BULK-FILE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:27 2026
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

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoBulkFileMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81)
)
if mibBuilder.loadTexts:
    ciscoBulkFileMIB.setRevisions(
        ("2002-06-10 00:00",
         "2002-05-15 00:00",
         "2001-08-22 00:00",
         "2001-08-01 00:00",
         "2001-06-26 17:00",
         "1998-10-29 17:00")
    )
if mibBuilder.loadTexts:
    ciscoBulkFileMIB.setLastUpdated("200206100000Z")
if mibBuilder.loadTexts:
    ciscoBulkFileMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBulkFileMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBulkFileMIB.setDescription("The MIB module for creating and deleting bulk files of SNMP data for file transfer.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBulkFileMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBObjects = _CiscoBulkFileMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1)
)
_CbfDefine_ObjectIdentity = ObjectIdentity
cbfDefine = _CbfDefine_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1)
)


class _CbfDefineMaxFiles_Type(Unsigned32):
    """Custom type cbfDefineMaxFiles based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CbfDefineMaxFiles_Type.__name__ = "Unsigned32"
_CbfDefineMaxFiles_Object = MibScalar
cbfDefineMaxFiles = _CbfDefineMaxFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 1),
    _CbfDefineMaxFiles_Type()
)
cbfDefineMaxFiles.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cbfDefineMaxFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineMaxFiles.setDescription("The maximum number of file definitions this system can hold in cbfDefineFileTable. A value of 0 indicates no configured limit. This object may be read-only on some systems. Changing this number does not disturb existing entries.")
_CbfDefineFiles_Type = Gauge32
_CbfDefineFiles_Object = MibScalar
cbfDefineFiles = _CbfDefineFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 2),
    _CbfDefineFiles_Type()
)
cbfDefineFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFiles.setDescription("The current number of file definitions in cbfDefineFileTable.")
_CbfDefineHighFiles_Type = Gauge32
_CbfDefineHighFiles_Object = MibScalar
cbfDefineHighFiles = _CbfDefineHighFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 3),
    _CbfDefineHighFiles_Type()
)
cbfDefineHighFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineHighFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineHighFiles.setDescription("The maximum value of cbfDefineFiles since system initialization.")
_CbfDefineFilesRefused_Type = Counter32
_CbfDefineFilesRefused_Object = MibScalar
cbfDefineFilesRefused = _CbfDefineFilesRefused_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 4),
    _CbfDefineFilesRefused_Type()
)
cbfDefineFilesRefused.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineFilesRefused.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFilesRefused.setDescription("The number of attempts to create a file definition that failed due to exceeding cbfDefineMaxFiles.")


class _CbfDefineMaxObjects_Type(Unsigned32):
    """Custom type cbfDefineMaxObjects based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CbfDefineMaxObjects_Type.__name__ = "Unsigned32"
_CbfDefineMaxObjects_Object = MibScalar
cbfDefineMaxObjects = _CbfDefineMaxObjects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 5),
    _CbfDefineMaxObjects_Type()
)
cbfDefineMaxObjects.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cbfDefineMaxObjects.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineMaxObjects.setDescription("The maximum total number of object selections to go with file definitions this system, that is, the total number of objects this system can hold in cbfDefineObjectTable. A value of 0 indicates no configured limit. This object may be read-only on some systems. Changing this number does not disturb existing entries.")
_CbfDefineObjects_Type = Gauge32
_CbfDefineObjects_Object = MibScalar
cbfDefineObjects = _CbfDefineObjects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 6),
    _CbfDefineObjects_Type()
)
cbfDefineObjects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineObjects.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjects.setDescription("The current number of object selections in cbfDefineObjectTable.")
_CbfDefineHighObjects_Type = Gauge32
_CbfDefineHighObjects_Object = MibScalar
cbfDefineHighObjects = _CbfDefineHighObjects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 7),
    _CbfDefineHighObjects_Type()
)
cbfDefineHighObjects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineHighObjects.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineHighObjects.setDescription("The maximum value of cbfDefineObjects since system initialization.")
_CbfDefineObjectsRefused_Type = Counter32
_CbfDefineObjectsRefused_Object = MibScalar
cbfDefineObjectsRefused = _CbfDefineObjectsRefused_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 8),
    _CbfDefineObjectsRefused_Type()
)
cbfDefineObjectsRefused.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineObjectsRefused.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectsRefused.setDescription("The number of attempts to create an object selection that failed due to exceeding cbfDefineMaxObjects.")
_CbfDefineFileTable_Object = MibTable
cbfDefineFileTable = _CbfDefineFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cbfDefineFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileTable.setDescription("A table of bulk file definition and creation controls.")
_CbfDefineFileEntry_Object = MibTableRow
cbfDefineFileEntry = _CbfDefineFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1)
)
cbfDefineFileEntry.setIndexNames(
    (0, "CISCO-BULK-FILE-MIB", "cbfDefineFileIndex"),
)
if mibBuilder.loadTexts:
    cbfDefineFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileEntry.setDescription("Information for creation of a bulk file. To creat a bulk file an application creates an entry in this table and corresponding entries in cbfDefineObjectTable. When the entry in this table and the corresponding entries in cbfDefineObjectTable are 'active' the appliction uses cbfDefineFileNow to create the file and a corresponding entry in cbfStatusFileTable. Deleting an entry in cbfDefineFileTable deletes all corresponding entries in cbfDefineObjectTable and cbfStatusFileTable. An entry may not be modified or deleted while its cbfDefineFileNow has the value 'running'.")


class _CbfDefineFileIndex_Type(Unsigned32):
    """Custom type cbfDefineFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CbfDefineFileIndex_Type.__name__ = "Unsigned32"
_CbfDefineFileIndex_Object = MibTableColumn
cbfDefineFileIndex = _CbfDefineFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 1),
    _CbfDefineFileIndex_Type()
)
cbfDefineFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cbfDefineFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileIndex.setDescription("An arbitrary integer to uniquely identify this entry. To create an entry a management application should pick a random number.")


class _CbfDefineFileName_Type(DisplayString):
    """Custom type cbfDefineFileName based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CbfDefineFileName_Type.__name__ = "DisplayString"
_CbfDefineFileName_Object = MibTableColumn
cbfDefineFileName = _CbfDefineFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 2),
    _CbfDefineFileName_Type()
)
cbfDefineFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileName.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileName.setDescription("The file name which is to be created. Explicit device or path choices in the value of this object override cbfDefineFileStorage.")


class _CbfDefineFileStorage_Type(Integer32):
    """Custom type cbfDefineFileStorage based on Integer32"""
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
        *(("ephemeral", 1),
          ("volatile", 2),
          ("permanent", 3))
    )


_CbfDefineFileStorage_Type.__name__ = "Integer32"
_CbfDefineFileStorage_Object = MibTableColumn
cbfDefineFileStorage = _CbfDefineFileStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 3),
    _CbfDefineFileStorage_Type()
)
cbfDefineFileStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileStorage.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileStorage.setDescription("The type of file storage to use: ephemeral data exists in small amounts until read volatile data exists in volatile memory permanent data survives reboot An ephemeral file is suitable to be read only one time. Note that this value is taken as advisory and may be overridden by explicit device or path choices in cbfDefineFile. A given system may support any or all of these.")


class _CbfDefineFileFormat_Type(Integer32):
    """Custom type cbfDefineFileFormat based on Integer32"""
    defaultValue = 2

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
        *(("standardBER", 1),
          ("bulkBinary", 2),
          ("bulkASCII", 3),
          ("variantBERWithCksum", 4),
          ("variantBinWithCksum", 5))
    )


_CbfDefineFileFormat_Type.__name__ = "Integer32"
_CbfDefineFileFormat_Object = MibTableColumn
cbfDefineFileFormat = _CbfDefineFileFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 4),
    _CbfDefineFileFormat_Type()
)
cbfDefineFileFormat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileFormat.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileFormat.setDescription("The format of the data in the file: StandardBER standard SNMP ASN.1 BER bulkBinary a binary format specified with this MIB bulkASCII a human-readable form of bulkBinary variantBERWithCksum ASN.1 BER encoding with checksum variantBinWithCksum a binary format with checksum A given system may support any or all of these.")


class _CbfDefineFileNow_Type(Integer32):
    """Custom type cbfDefineFileNow based on Integer32"""
    defaultValue = 1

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
        *(("notActive", 1),
          ("ready", 2),
          ("create", 3),
          ("running", 4),
          ("forcedCreate", 5))
    )


_CbfDefineFileNow_Type.__name__ = "Integer32"
_CbfDefineFileNow_Object = MibTableColumn
cbfDefineFileNow = _CbfDefineFileNow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 5),
    _CbfDefineFileNow_Type()
)
cbfDefineFileNow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileNow.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileNow.setDescription("The control to cause file creation. The only values that can be set are 'create' and 'forcedCreate'. These can be set only when the value is 'ready'. Setting it to 'create' begins a file creation and creates a corresponding entry in cbfStatusFileTable. The system may choose to use an already existing copy of the file instead of creating a new one. This may happen if there has been no configuration change on the system and a request to recreate the file is received. Setting this object to 'forcedCreate' forces the system to create a new copy of the file. The value is 'notActve' as long as cbfDefineFileEntryStatus or any corresponding cbfDefineObjectEntryStatus is not active. When cbfDefineFileEntryStatus becomes active and all corresponding cbfDefineObjectEntryStatuses are active this object automatically goes to 'ready'.")
_CbfDefineFileEntryStatus_Type = RowStatus
_CbfDefineFileEntryStatus_Object = MibTableColumn
cbfDefineFileEntryStatus = _CbfDefineFileEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 6),
    _CbfDefineFileEntryStatus_Type()
)
cbfDefineFileEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileEntryStatus.setDescription("The control that allows creation, modification, and deletion of entries. For detailed rules see the DESCRIPTION for cbfDefineFileEntry.")


class _CbfDefineFileNotifyOnCompletion_Type(TruthValue):
    """Custom type cbfDefineFileNotifyOnCompletion based on TruthValue"""
    defaultValue = 2


_CbfDefineFileNotifyOnCompletion_Type.__name__ = "TruthValue"
_CbfDefineFileNotifyOnCompletion_Object = MibTableColumn
cbfDefineFileNotifyOnCompletion = _CbfDefineFileNotifyOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 9, 1, 7),
    _CbfDefineFileNotifyOnCompletion_Type()
)
cbfDefineFileNotifyOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineFileNotifyOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineFileNotifyOnCompletion.setDescription("This controls the cbfDefineFileCompletion notification. If true, cbfDefineFileCompletion notification will be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CbfDefineObjectTable_Object = MibTable
cbfDefineObjectTable = _CbfDefineObjectTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10)
)
if mibBuilder.loadTexts:
    cbfDefineObjectTable.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectTable.setDescription("A table of objects to go in bulk files.")
_CbfDefineObjectEntry_Object = MibTableRow
cbfDefineObjectEntry = _CbfDefineObjectEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1)
)
cbfDefineObjectEntry.setIndexNames(
    (0, "CISCO-BULK-FILE-MIB", "cbfDefineFileIndex"),
    (0, "CISCO-BULK-FILE-MIB", "cbfDefineObjectIndex"),
)
if mibBuilder.loadTexts:
    cbfDefineObjectEntry.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectEntry.setDescription("Information about one object for a particular file. An application uses cbfDefineObjectEntryStatus to create entries in this table in correspondence with entries in cbfDefineFileTable, which must be created first. Entries in this table may not be changed, created or deleted while the corresponding value of cbfDefineFileNow is 'running'.")


class _CbfDefineObjectIndex_Type(Unsigned32):
    """Custom type cbfDefineObjectIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CbfDefineObjectIndex_Type.__name__ = "Unsigned32"
_CbfDefineObjectIndex_Object = MibTableColumn
cbfDefineObjectIndex = _CbfDefineObjectIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 1),
    _CbfDefineObjectIndex_Type()
)
cbfDefineObjectIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cbfDefineObjectIndex.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectIndex.setDescription("An arbitrary integer to uniquely identify this entry. The numeric order of the entries controls the order of the objects in the file.")


class _CbfDefineObjectClass_Type(Integer32):
    """Custom type cbfDefineObjectClass based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("object", 1),
          ("lexicalTable", 2),
          ("leastCpuTable", 3))
    )


_CbfDefineObjectClass_Type.__name__ = "Integer32"
_CbfDefineObjectClass_Object = MibTableColumn
cbfDefineObjectClass = _CbfDefineObjectClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 2),
    _CbfDefineObjectClass_Type()
)
cbfDefineObjectClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineObjectClass.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectClass.setDescription("The meaning of each object class is given below: object a single MIB object is retrieved. lexicalTable an entire table or partial table is retrieved in lexical order of rows. leastCpuTable an entire table is retrieved with lowest CPU utilization. Lexical ordering of rows may not be maintained and is dependent upon individual MIB implementation.")


class _CbfDefineObjectID_Type(ObjectIdentifier):
    """Custom type cbfDefineObjectID based on ObjectIdentifier"""
    defaultValue = (0, 0)


_CbfDefineObjectID_Type.__name__ = "ObjectIdentifier"
_CbfDefineObjectID_Object = MibTableColumn
cbfDefineObjectID = _CbfDefineObjectID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 3),
    _CbfDefineObjectID_Type()
)
cbfDefineObjectID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineObjectID.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectID.setDescription("The object identifier of a MIB object to be included in the file. If cbfDefineObjectClass is 'object' this must be a full OID, including all instance information. If cbfDefineObjectClass is 'lexicalTable' or 'leastCpuTable' this must be the OID of the table-defining SEQUENCE OF registration point.")
_CbfDefineObjectEntryStatus_Type = RowStatus
_CbfDefineObjectEntryStatus_Object = MibTableColumn
cbfDefineObjectEntryStatus = _CbfDefineObjectEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 4),
    _CbfDefineObjectEntryStatus_Type()
)
cbfDefineObjectEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineObjectEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectEntryStatus.setDescription("The control that allows creation, modification, and deletion of entries. For detailed rules see the DESCRIPTION for cbfDefineObjectEntry.")


class _CbfDefineObjectTableInstance_Type(ObjectIdentifier):
    """Custom type cbfDefineObjectTableInstance based on ObjectIdentifier"""
    defaultValue = (0, 0)


_CbfDefineObjectTableInstance_Type.__name__ = "ObjectIdentifier"
_CbfDefineObjectTableInstance_Object = MibTableColumn
cbfDefineObjectTableInstance = _CbfDefineObjectTableInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 5),
    _CbfDefineObjectTableInstance_Type()
)
cbfDefineObjectTableInstance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineObjectTableInstance.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectTableInstance.setDescription("If cbfDefineObjectClass is 'lexicalTable', then this object represents the starting instance in the cbfDefineObjectID table. The file created will have entries starting from the lexicographically next instance of the OID represented by this object. For Eg: ------- Let us assume we are polling ifTable and we have information till the second row(ifIndex.2). Now we may be interested in 10 rows lexically following the second row. So, we set cbfDefineObjectTableInstance as ifIndex.2 and cbfDefineObjectNumEntries as 10. We will get information for the next 10 rows or if there are less than 10 populated rows, we will receive information till the end of the table is reached. The default value for this object is zeroDotZero. If this object has the value of zeroDotZero and cbfDefineObjectNumEntries has value 0, then the whole table(represented by cbfDefineObjectID) is retrieved. If this object has the value of zeroDotZero, cbfDefineObjectNumEntries has value n (>0) and there are m(>0) entries in the table(represented by cbfDefineObjectID) then the first n entries in the table are retrieved if n < m. If n >= m, then the whole table is retrieved. When the value of cbfDefineObjectNumEntries is 0, it means all the entries in the table(represented by cbfDefineObjectID) which lexicographically follow cbfDefineObjectTableInstance are retrieved. This object is irrelevent if cbfDefineObjectClass is not 'lexicalTable'.")


class _CbfDefineObjectNumEntries_Type(Unsigned32):
    """Custom type cbfDefineObjectNumEntries based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CbfDefineObjectNumEntries_Type.__name__ = "Unsigned32"
_CbfDefineObjectNumEntries_Object = MibTableColumn
cbfDefineObjectNumEntries = _CbfDefineObjectNumEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 6),
    _CbfDefineObjectNumEntries_Type()
)
cbfDefineObjectNumEntries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cbfDefineObjectNumEntries.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectNumEntries.setDescription("If cbfDefineObjectClass is 'lexicalTable', then this object represents the maximum number of entries which will be populated in the file starting from the lexicographically next instance of the OID represented by cbfDefineObjectTableInstance. This object is irrelevent if cbfDefineObjectClass is not 'lexicalTable'. Refer to the description of cbfDefineObjectTableInstance for examples and different scenarios relating to this object.")
_CbfDefineObjectLastPolledInst_Type = ObjectIdentifier
_CbfDefineObjectLastPolledInst_Object = MibTableColumn
cbfDefineObjectLastPolledInst = _CbfDefineObjectLastPolledInst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 1, 10, 1, 7),
    _CbfDefineObjectLastPolledInst_Type()
)
cbfDefineObjectLastPolledInst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfDefineObjectLastPolledInst.setStatus("current")
if mibBuilder.loadTexts:
    cbfDefineObjectLastPolledInst.setDescription("This object represents the last polled instance in the table. The value represented by this object will be relevent only if the corresponding cbfStatusFileState is emptied(3) for ephemeral files or ready(2) for volatile or permanent files. A value of zeroDotZero indicates an absence of last polled object. An NMS can use the value of this object and populate the cbfDefineObjectTableInstance to retrieve a contiguous set of rows in a table.")
_CbfStatus_ObjectIdentity = ObjectIdentity
cbfStatus = _CbfStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2)
)


class _CbfStatusMaxFiles_Type(Unsigned32):
    """Custom type cbfStatusMaxFiles based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CbfStatusMaxFiles_Type.__name__ = "Unsigned32"
_CbfStatusMaxFiles_Object = MibScalar
cbfStatusMaxFiles = _CbfStatusMaxFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 1),
    _CbfStatusMaxFiles_Type()
)
cbfStatusMaxFiles.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cbfStatusMaxFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusMaxFiles.setDescription("The maximum number of file statuses this system can hold in cbfStatusFileTable. A value of 0 indicates no configured limit. This object may be read-only on some systems. Changing this number deletes the oldest finished entries until the new limit is satisfied.")
_CbfStatusFiles_Type = Gauge32
_CbfStatusFiles_Object = MibScalar
cbfStatusFiles = _CbfStatusFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 2),
    _CbfStatusFiles_Type()
)
cbfStatusFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfStatusFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFiles.setDescription("The current number of file statuses in cbfStatusFileTable.")
_CbfStatusHighFiles_Type = Gauge32
_CbfStatusHighFiles_Object = MibScalar
cbfStatusHighFiles = _CbfStatusHighFiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 3),
    _CbfStatusHighFiles_Type()
)
cbfStatusHighFiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfStatusHighFiles.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusHighFiles.setDescription("The maximum value of cbfStatusFiles since system initialization.")
_CbfStatusFilesBumped_Type = Counter32
_CbfStatusFilesBumped_Object = MibScalar
cbfStatusFilesBumped = _CbfStatusFilesBumped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 4),
    _CbfStatusFilesBumped_Type()
)
cbfStatusFilesBumped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfStatusFilesBumped.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFilesBumped.setDescription("The number times the oldest entry was deleted due to exceeding cbfStatusMaxFiles.")
_CbfStatusFileTable_Object = MibTable
cbfStatusFileTable = _CbfStatusFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cbfStatusFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileTable.setDescription("A table of bulk file status.")
_CbfStatusFileEntry_Object = MibTableRow
cbfStatusFileEntry = _CbfStatusFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5, 1)
)
cbfStatusFileEntry.setIndexNames(
    (0, "CISCO-BULK-FILE-MIB", "cbfDefineFileIndex"),
    (0, "CISCO-BULK-FILE-MIB", "cbfStatusFileIndex"),
)
if mibBuilder.loadTexts:
    cbfStatusFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileEntry.setDescription("Status for a particular file. An entry exists in this table for each time cbfDefineFileNow has been set to 'create' and the corresponding entry here has not been explicitly deleted by the application or bumped to make room for a new entry. Deleting an entry with cbfStatusFileState 'running' aborts the file creation attempt. It is implementation and file-system specific whether deleting the entry also deletes the file.")


class _CbfStatusFileIndex_Type(Unsigned32):
    """Custom type cbfStatusFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CbfStatusFileIndex_Type.__name__ = "Unsigned32"
_CbfStatusFileIndex_Object = MibTableColumn
cbfStatusFileIndex = _CbfStatusFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5, 1, 1),
    _CbfStatusFileIndex_Type()
)
cbfStatusFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cbfStatusFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileIndex.setDescription("An arbitrary integer to uniquely identify this file. The numeric order of the entries implies the creation order of the files.")


class _CbfStatusFileState_Type(Integer32):
    """Custom type cbfStatusFileState based on Integer32"""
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
        *(("running", 1),
          ("ready", 2),
          ("emptied", 3),
          ("noSpace", 4),
          ("badName", 5),
          ("writeErr", 6),
          ("noMem", 7),
          ("buffErr", 8),
          ("aborted", 9))
    )


_CbfStatusFileState_Type.__name__ = "Integer32"
_CbfStatusFileState_Object = MibTableColumn
cbfStatusFileState = _CbfStatusFileState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5, 1, 2),
    _CbfStatusFileState_Type()
)
cbfStatusFileState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfStatusFileState.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileState.setDescription("The file state: running data is being written to the file ready the file is ready to be read emptied an ephemeral file was successfully consumed noSpace no data due to insufficient file space badName no data due to a name or path problem writeErr no data due to fatal file write error noMem no data due to insufficient dynamic memory buffErr implementation buffer too small aborted short terminated by operator command Only the 'ready' state implies that the file is available for transfer. The disposition of files after an error is implementation and file-syste specific.")
_CbfStatusFileCompletionTime_Type = TimeStamp
_CbfStatusFileCompletionTime_Object = MibTableColumn
cbfStatusFileCompletionTime = _CbfStatusFileCompletionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5, 1, 3),
    _CbfStatusFileCompletionTime_Type()
)
cbfStatusFileCompletionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cbfStatusFileCompletionTime.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileCompletionTime.setDescription("The value of sysUpTime when the creation attempt completed. A value of 0 indicates not complete. For ephemeral files this is the time when cbfStatusFileState goes to 'emptied'. For others this is the time when the state leaves 'running'.")
_CbfStatusFileEntryStatus_Type = RowStatus
_CbfStatusFileEntryStatus_Object = MibTableColumn
cbfStatusFileEntryStatus = _CbfStatusFileEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 1, 2, 5, 1, 4),
    _CbfStatusFileEntryStatus_Type()
)
cbfStatusFileEntryStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cbfStatusFileEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cbfStatusFileEntryStatus.setDescription("The control that allows deletion of entries. For detailed rules see the DESCRIPTION for cbfStatusFileEntry. This object may not be set to any value other than 'destroy'.")
_CiscoBulkFileMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBNotificationPrefix = _CiscoBulkFileMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 2)
)
_CiscoBulkFileMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBNotifications = _CiscoBulkFileMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 2, 0)
)
_CiscoBulkFileMIBConformance_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBConformance = _CiscoBulkFileMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3)
)
_CiscoBulkFileMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBCompliances = _CiscoBulkFileMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 1)
)
_CiscoBulkFileMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBulkFileMIBGroups = _CiscoBulkFileMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 2)
)

# Managed Objects groups

ciscoBulkFileDefineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 2, 1)
)
ciscoBulkFileDefineGroup.setObjects(
      *(("CISCO-BULK-FILE-MIB", "cbfDefineMaxFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineHighFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFilesRefused"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineMaxObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineHighObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectsRefused"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileName"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileStorage"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileFormat"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileNow"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileEntryStatus"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileNotifyOnCompletion"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectClass"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectID"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoBulkFileDefineGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoBulkFileDefineGroup.setDescription("Bulk file definition management.")

ciscoBulkFileStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 2, 2)
)
ciscoBulkFileStatusGroup.setObjects(
      *(("CISCO-BULK-FILE-MIB", "cbfStatusMaxFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusHighFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFilesBumped"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFileState"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFileCompletionTime"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFileEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoBulkFileStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBulkFileStatusGroup.setDescription("Bulk file status management.")

ciscoBulkFileDefineGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 2, 4)
)
ciscoBulkFileDefineGroupRev1.setObjects(
      *(("CISCO-BULK-FILE-MIB", "cbfDefineMaxFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineHighFiles"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFilesRefused"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineMaxObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineHighObjects"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectsRefused"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileName"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileStorage"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileFormat"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileNow"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileEntryStatus"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineFileNotifyOnCompletion"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectClass"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectID"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectEntryStatus"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectTableInstance"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectNumEntries"),
        ("CISCO-BULK-FILE-MIB", "cbfDefineObjectLastPolledInst"))
)
if mibBuilder.loadTexts:
    ciscoBulkFileDefineGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBulkFileDefineGroupRev1.setDescription("Bulk file definition management.")


# Notification objects

cbfDefineFileCompletion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 2, 0, 1)
)
cbfDefineFileCompletion.setObjects(
      *(("CISCO-BULK-FILE-MIB", "cbfStatusFileState"),
        ("CISCO-BULK-FILE-MIB", "cbfStatusFileCompletionTime"))
)
if mibBuilder.loadTexts:
    cbfDefineFileCompletion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cbfDefineFileCompletion.setDescription("A cbfDefineFileCompletion notification is sent on the following conditions : - completion of a file consumption operation in case of ephemeral files. - completion of file creation operation in case of volatile or permanent files. - any error during file creation.")


# Notifications groups

ciscoBulkFileNotiGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 2, 3)
)
ciscoBulkFileNotiGroup.setObjects(
    ("CISCO-BULK-FILE-MIB", "cbfDefineFileCompletion")
)
if mibBuilder.loadTexts:
    ciscoBulkFileNotiGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileNotiGroup.setDescription("A collection of notification objects for supporting Bulk file notification management.")


# Agent capabilities


# Module compliance

ciscoBulkFileMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 1, 1)
)
ciscoBulkFileMIBCompliance.setObjects(
      *(("CISCO-BULK-FILE-MIB", "ciscoBulkFileDefineGroup"),
        ("CISCO-BULK-FILE-MIB", "ciscoBulkFileStatusGroup"),
        ("CISCO-BULK-FILE-MIB", "ciscoBulkFileNotiGroup"))
)
if mibBuilder.loadTexts:
    ciscoBulkFileMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Bulk File MIB. Implementation of this MIB is based on individual product needs.")

ciscoBulkFileMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 81, 3, 1, 2)
)
ciscoBulkFileMIBComplianceRev1.setObjects(
      *(("CISCO-BULK-FILE-MIB", "ciscoBulkFileDefineGroupRev1"),
        ("CISCO-BULK-FILE-MIB", "ciscoBulkFileStatusGroup"),
        ("CISCO-BULK-FILE-MIB", "ciscoBulkFileNotiGroup"))
)
if mibBuilder.loadTexts:
    ciscoBulkFileMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBulkFileMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Bulk File MIB. Implementation of this MIB is based on individual product needs.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BULK-FILE-MIB",
    **{"ciscoBulkFileMIB": ciscoBulkFileMIB,
       "ciscoBulkFileMIBObjects": ciscoBulkFileMIBObjects,
       "cbfDefine": cbfDefine,
       "cbfDefineMaxFiles": cbfDefineMaxFiles,
       "cbfDefineFiles": cbfDefineFiles,
       "cbfDefineHighFiles": cbfDefineHighFiles,
       "cbfDefineFilesRefused": cbfDefineFilesRefused,
       "cbfDefineMaxObjects": cbfDefineMaxObjects,
       "cbfDefineObjects": cbfDefineObjects,
       "cbfDefineHighObjects": cbfDefineHighObjects,
       "cbfDefineObjectsRefused": cbfDefineObjectsRefused,
       "cbfDefineFileTable": cbfDefineFileTable,
       "cbfDefineFileEntry": cbfDefineFileEntry,
       "cbfDefineFileIndex": cbfDefineFileIndex,
       "cbfDefineFileName": cbfDefineFileName,
       "cbfDefineFileStorage": cbfDefineFileStorage,
       "cbfDefineFileFormat": cbfDefineFileFormat,
       "cbfDefineFileNow": cbfDefineFileNow,
       "cbfDefineFileEntryStatus": cbfDefineFileEntryStatus,
       "cbfDefineFileNotifyOnCompletion": cbfDefineFileNotifyOnCompletion,
       "cbfDefineObjectTable": cbfDefineObjectTable,
       "cbfDefineObjectEntry": cbfDefineObjectEntry,
       "cbfDefineObjectIndex": cbfDefineObjectIndex,
       "cbfDefineObjectClass": cbfDefineObjectClass,
       "cbfDefineObjectID": cbfDefineObjectID,
       "cbfDefineObjectEntryStatus": cbfDefineObjectEntryStatus,
       "cbfDefineObjectTableInstance": cbfDefineObjectTableInstance,
       "cbfDefineObjectNumEntries": cbfDefineObjectNumEntries,
       "cbfDefineObjectLastPolledInst": cbfDefineObjectLastPolledInst,
       "cbfStatus": cbfStatus,
       "cbfStatusMaxFiles": cbfStatusMaxFiles,
       "cbfStatusFiles": cbfStatusFiles,
       "cbfStatusHighFiles": cbfStatusHighFiles,
       "cbfStatusFilesBumped": cbfStatusFilesBumped,
       "cbfStatusFileTable": cbfStatusFileTable,
       "cbfStatusFileEntry": cbfStatusFileEntry,
       "cbfStatusFileIndex": cbfStatusFileIndex,
       "cbfStatusFileState": cbfStatusFileState,
       "cbfStatusFileCompletionTime": cbfStatusFileCompletionTime,
       "cbfStatusFileEntryStatus": cbfStatusFileEntryStatus,
       "ciscoBulkFileMIBNotificationPrefix": ciscoBulkFileMIBNotificationPrefix,
       "ciscoBulkFileMIBNotifications": ciscoBulkFileMIBNotifications,
       "cbfDefineFileCompletion": cbfDefineFileCompletion,
       "ciscoBulkFileMIBConformance": ciscoBulkFileMIBConformance,
       "ciscoBulkFileMIBCompliances": ciscoBulkFileMIBCompliances,
       "ciscoBulkFileMIBCompliance": ciscoBulkFileMIBCompliance,
       "ciscoBulkFileMIBComplianceRev1": ciscoBulkFileMIBComplianceRev1,
       "ciscoBulkFileMIBGroups": ciscoBulkFileMIBGroups,
       "ciscoBulkFileDefineGroup": ciscoBulkFileDefineGroup,
       "ciscoBulkFileStatusGroup": ciscoBulkFileStatusGroup,
       "ciscoBulkFileNotiGroup": ciscoBulkFileNotiGroup,
       "ciscoBulkFileDefineGroupRev1": ciscoBulkFileDefineGroupRev1}
)
