# SNMP MIB module (ACCOUNTING-CONTROL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ACCOUNTING-CONTROL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:12 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 iso) = mibBuilder.importSymbols(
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
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TruthValue")


# MODULE-IDENTITY

accountingControlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17)
)
if mibBuilder.loadTexts:
    accountingControlMIB.setLastUpdated("9611052000Z")
if mibBuilder.loadTexts:
    accountingControlMIB.setOrganization("IETF AToM MIB Working Group")
if mibBuilder.loadTexts:
    accountingControlMIB.setContactInfo("Keith McCloghrie Cisco Systems, Inc. 170 West Tasman Drive, San Jose CA 95134-1706. Phone: +1 408 526 5260 Email: kzm@cisco.com")
if mibBuilder.loadTexts:
    accountingControlMIB.setDescription("The MIB module for managing the collection and storage of accounting information for connections in a connection- oriented network such as ATM.")


# Types definitions


# TEXTUAL-CONVENTIONS



class DataCollectionSubtree(TextualConvention, ObjectIdentifier):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The subtree component of a (subtree, list) tuple. Such a (subtree, list) tuple defines a set of objects and their values to be collected as accounting data for a connection. The subtree specifies a single OBJECT IDENTIFIER value such that each object in the set is named by the subtree value appended with a single additional sub-identifier."


class DataCollectionList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "The list component of a (subtree, list) tuple. Such a (subtree, list) tuple defines a set of objects and their values to be collected as accounting data for a connection. The subtree specifies a single OBJECT IDENTIFIER value such that each object in the set is named by the subtree value appended with a single additional sub-identifier. The list specifies a set of data items, where the presence of an item in the list indicates that the item is (to be) present in the data collected for a connection; the absence of an item from the list indicates that the item is not (to be) present in the data collected for a connection. Each data item is represented by an integer which when appended (as as additional sub-identifier) to the OBJECT IDENTIFIER value of the subtree identified by the tuple, is the name of an object defining that data item (its description and its syntax). The list is specified as an OCTET STRING in which each data item is represented by a single bit, where data items 1 through 8 are represented by the bits in the first octet, data items 9 through 16 by the bits in the second octet, etc. In each octet, the lowest numbered data item is represented by the most significant bit, and the highest numbered data item by the least significant bit. A data item is present in the list when its bit is set, and absent when its bit is reset. If the length of an OCTET STRING value is too short to represent one or more data items defined in a subtree, then those data items are absent from the set identified by the tuple of that subtree and that OCTET STRING value."


class FileIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary integer value identifying a file into which accounting data is being collected."


# MIB Managed Objects in the order of their OIDs

_AcctngMIBObjects_ObjectIdentity = ObjectIdentity
acctngMIBObjects = _AcctngMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1)
)
_AcctngSelectionControl_ObjectIdentity = ObjectIdentity
acctngSelectionControl = _AcctngSelectionControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1)
)
_AcctngSelectionTable_Object = MibTable
acctngSelectionTable = _AcctngSelectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1)
)
if mibBuilder.loadTexts:
    acctngSelectionTable.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionTable.setDescription("A list of accounting information selection entries. Note that additions, modifications and deletions of entries in this table can occur at any time, but such changes only take effect on the next occasion when collection begins into a new file. Thus, between modification and the next 'swap', the content of this table does not reflect the current selection.")
_AcctngSelectionEntry_Object = MibTableRow
acctngSelectionEntry = _AcctngSelectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1)
)
acctngSelectionEntry.setIndexNames(
    (0, "ACCOUNTING-CONTROL-MIB", "acctngSelectionIndex"),
)
if mibBuilder.loadTexts:
    acctngSelectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionEntry.setDescription("An entry identifying an (subtree, list) tuple used to select a set of accounting information which is to be collected.")


class _AcctngSelectionIndex_Type(Integer32):
    """Custom type acctngSelectionIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AcctngSelectionIndex_Type.__name__ = "Integer32"
_AcctngSelectionIndex_Object = MibTableColumn
acctngSelectionIndex = _AcctngSelectionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 1),
    _AcctngSelectionIndex_Type()
)
acctngSelectionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    acctngSelectionIndex.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionIndex.setDescription("An arbitrary integer value which uniquely identifies a tuple stored in this table. This value is required to be the permanent 'handle' for an entry in this table for as long as that entry exists, including across restarts and power outages.")
_AcctngSelectionSubtree_Type = DataCollectionSubtree
_AcctngSelectionSubtree_Object = MibTableColumn
acctngSelectionSubtree = _AcctngSelectionSubtree_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 2),
    _AcctngSelectionSubtree_Type()
)
acctngSelectionSubtree.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngSelectionSubtree.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionSubtree.setDescription("The combination of acctngSelectionSubtree and acctngSelectionList specifies one (subtree, list) tuple which is to be collected.")
_AcctngSelectionList_Type = DataCollectionList
_AcctngSelectionList_Object = MibTableColumn
acctngSelectionList = _AcctngSelectionList_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 3),
    _AcctngSelectionList_Type()
)
acctngSelectionList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngSelectionList.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionList.setDescription("The combination of acctngSelectionSubtree and acctngSelectionList specifies one (subtree, list) tuple which is to be collected.")
_AcctngSelectionFile_Type = FileIndex
_AcctngSelectionFile_Object = MibTableColumn
acctngSelectionFile = _AcctngSelectionFile_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 4),
    _AcctngSelectionFile_Type()
)
acctngSelectionFile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngSelectionFile.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionFile.setDescription("An indication of the file into which the accounting information identified by this entry is to be stored. If there is no conceptual row in the acctngFileTable for which the value of acctngFileIndex has the same value as this object, then the information selected by this entry is not collected.")


class _AcctngSelectionType_Type(OctetString):
    """Custom type acctngSelectionType based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_AcctngSelectionType_Type.__name__ = "OctetString"
_AcctngSelectionType_Object = MibTableColumn
acctngSelectionType = _AcctngSelectionType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 5),
    _AcctngSelectionType_Type()
)
acctngSelectionType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngSelectionType.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionType.setDescription("Indicates the types of connections for which the information selected by this entry are to be collected.")
_AcctngSelectionRowStatus_Type = RowStatus
_AcctngSelectionRowStatus_Object = MibTableColumn
acctngSelectionRowStatus = _AcctngSelectionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 1, 1, 1, 6),
    _AcctngSelectionRowStatus_Type()
)
acctngSelectionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngSelectionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    acctngSelectionRowStatus.setDescription("The status of this conceptual row. An agent may refuse to create new conceptual rows and/or modify existing conceptual rows, if such creation/modification would cause multiple rows to have the same values of acctngSelectionSubtree and acctngSelectionList. A conceptual row can not have the status of 'active' until values have been assigned to the acctngSelectionSubtree, acctngSelectionList and acctngSelectionFile columnar objects within that row. An agent must not refuse to change the values of the acctngSelectionSubtree, acctngSelectionList and acctngSelectionFile columnar objects within a conceptual row even while that row's status is 'active'. Similarly, an agent must not refuse to destroy an existing conceptual row while the file referenced by that row's instance of acctngSelectionFile is in active use, i.e., while the corresponding instance of acctngFileRowStatus has the value 'active'. However, such changes only take effect upon the next occasion when collection begins into a new (version of the) file.")
_AcctngFileControl_ObjectIdentity = ObjectIdentity
acctngFileControl = _AcctngFileControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2)
)
_AcctngFileTable_Object = MibTable
acctngFileTable = _AcctngFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1)
)
if mibBuilder.loadTexts:
    acctngFileTable.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileTable.setDescription("A list of files into which accounting information is to be stored.")
_AcctngFileEntry_Object = MibTableRow
acctngFileEntry = _AcctngFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1)
)
acctngFileEntry.setIndexNames(
    (0, "ACCOUNTING-CONTROL-MIB", "acctngFileIndex"),
)
if mibBuilder.loadTexts:
    acctngFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileEntry.setDescription("An entry identifying a file into which accounting information is to be collected.")
_AcctngFileIndex_Type = FileIndex
_AcctngFileIndex_Object = MibTableColumn
acctngFileIndex = _AcctngFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 1),
    _AcctngFileIndex_Type()
)
acctngFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    acctngFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileIndex.setDescription("A unique value identifying a file into which accounting data is to be stored. This value is required to be the permanent 'handle' for an entry in this table for as long as that entry exists, including across restarts and power outages.")


class _AcctngFileName_Type(DisplayString):
    """Custom type acctngFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_AcctngFileName_Type.__name__ = "DisplayString"
_AcctngFileName_Object = MibTableColumn
acctngFileName = _AcctngFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 2),
    _AcctngFileName_Type()
)
acctngFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileName.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileName.setDescription("The name of the file into which accounting data is to be stored. If files are named using suffixes, then the name of the current file is the concatenation of acctngFileName and acctngFileNameSuffix. An agent will respond with an error (e.g., 'wrongValue') to a management set operation which attempts to modify the value of this object to the same value as already held by another instance of acctngFileName. An agent will also respond with an error (e.g., 'wrongValue') if the new value is invalid for use as a file name on the local file system (e.g., many file systems do not support white space embedded in file names). The value of this object can not be modified while the corresponding instance of acctngFileRowStatus is 'active'.")


class _AcctngFileNameSuffix_Type(DisplayString):
    """Custom type acctngFileNameSuffix based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_AcctngFileNameSuffix_Type.__name__ = "DisplayString"
_AcctngFileNameSuffix_Object = MibTableColumn
acctngFileNameSuffix = _AcctngFileNameSuffix_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 3),
    _AcctngFileNameSuffix_Type()
)
acctngFileNameSuffix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    acctngFileNameSuffix.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileNameSuffix.setDescription("The suffix, if any, of the name of a file into which accounting data is currently being stored. If suffixes are not used, then the value of this object is the zero-length string. Note that if a separator, such as a period, is used in appending the suffix to the file name, then that separator appears as the first character of this value.")


class _AcctngFileDescription_Type(DisplayString):
    """Custom type acctngFileDescription based on DisplayString"""
    defaultValue = OctetString("")


_AcctngFileDescription_Type.__name__ = "DisplayString"
_AcctngFileDescription_Object = MibTableColumn
acctngFileDescription = _AcctngFileDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 4),
    _AcctngFileDescription_Type()
)
acctngFileDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileDescription.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileDescription.setDescription("The textual description of the accounting data which will be stored (on the next occasion) when header information is stored in the file. The value of this object may be modified at any time.")


class _AcctngFileCommand_Type(Integer32):
    """Custom type acctngFileCommand based on Integer32"""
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
          ("cmdInProgress", 2),
          ("swapToNewFile", 3),
          ("collectNow", 4))
    )


_AcctngFileCommand_Type.__name__ = "Integer32"
_AcctngFileCommand_Object = MibTableColumn
acctngFileCommand = _AcctngFileCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 5),
    _AcctngFileCommand_Type()
)
acctngFileCommand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileCommand.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileCommand.setDescription("A control object for the collection of accounting data. When read the value is either 'idle' or 'cmdInProgress'. Writing a value is only allowed when the current value is 'idle'. When a value is successfully written, the value changes to 'cmdInProgress' until completion of the action, at which time the value reverts to 'idle'. Actions are invoked by writing the following values: 'swapToNewFile' - the collection of data into the current file is terminated, and collection continues into a new (version of the) file. 'collectNow' - the agent creates and stores a connection record into the current file for each active connection having a type matching acctngSelectionType and an age greater than acctngFileMinAge.")


class _AcctngFileMaximumSize_Type(Integer32):
    """Custom type acctngFileMaximumSize based on Integer32"""
    defaultValue = 5000000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 2147483647),
    )


_AcctngFileMaximumSize_Type.__name__ = "Integer32"
_AcctngFileMaximumSize_Object = MibTableColumn
acctngFileMaximumSize = _AcctngFileMaximumSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 6),
    _AcctngFileMaximumSize_Type()
)
acctngFileMaximumSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileMaximumSize.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileMaximumSize.setUnits("bytes")
if mibBuilder.loadTexts:
    acctngFileMaximumSize.setDescription("The maximum size of the file (including header information). When the file of collected data reaches this size, either the agent automatically swaps to a new version (i.e., a new value acctngFileNameSuffix) of the file, or new records are discarded. Since a file must contain an integral number of connection records, the actual maximum size of the file may be just less OR Just greater than the value of this object. The value of this object can not be modified while the corresponding instance of acctngFileRowStatus is 'active'. The largest value of the maximum file size in some agents will be less than 2147483647 bytes.")


class _AcctngFileCurrentSize_Type(Integer32):
    """Custom type acctngFileCurrentSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AcctngFileCurrentSize_Type.__name__ = "Integer32"
_AcctngFileCurrentSize_Object = MibTableColumn
acctngFileCurrentSize = _AcctngFileCurrentSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 7),
    _AcctngFileCurrentSize_Type()
)
acctngFileCurrentSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    acctngFileCurrentSize.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileCurrentSize.setUnits("bytes")
if mibBuilder.loadTexts:
    acctngFileCurrentSize.setDescription("The current size of the file into which data is currently being collected, including header information.")


class _AcctngFileFormat_Type(Integer32):
    """Custom type acctngFileFormat based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("ber", 2))
    )


_AcctngFileFormat_Type.__name__ = "Integer32"
_AcctngFileFormat_Object = MibTableColumn
acctngFileFormat = _AcctngFileFormat_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 8),
    _AcctngFileFormat_Type()
)
acctngFileFormat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileFormat.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileFormat.setDescription("An indication of the format by which the accounting data is to stored in the file. If the value is modified, the new value takes effect after the next 'swap' to a new file. The value ber(2) indicates the standard format.")


class _AcctngFileCollectMode_Type(OctetString):
    """Custom type acctngFileCollectMode based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_AcctngFileCollectMode_Type.__name__ = "OctetString"
_AcctngFileCollectMode_Object = MibTableColumn
acctngFileCollectMode = _AcctngFileCollectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 9),
    _AcctngFileCollectMode_Type()
)
acctngFileCollectMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileCollectMode.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileCollectMode.setDescription("An indication of when accounting data is to be written into this file. Note that in addition to the occasions indicated by the value of this object, an agent always writes information on appropriate connections to the file when the corresponding instance of acctngFileCommand is set to 'collectNow'. - 'onRelease' - whenever a connection (or possibly, connection attempt) is terminated, either through a Release message or through management removal, information on that connection is written. - 'periodically' - information on appropriate connections is written on the expiry of a periodic timer, This value may be modified at any time.")


class _AcctngFileCollectFailedAttempts_Type(OctetString):
    """Custom type acctngFileCollectFailedAttempts based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_AcctngFileCollectFailedAttempts_Type.__name__ = "OctetString"
_AcctngFileCollectFailedAttempts_Object = MibTableColumn
acctngFileCollectFailedAttempts = _AcctngFileCollectFailedAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 10),
    _AcctngFileCollectFailedAttempts_Type()
)
acctngFileCollectFailedAttempts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileCollectFailedAttempts.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileCollectFailedAttempts.setDescription("An indication of whether connection data is to be collected for failed connection attempts when the value of the corresponding instance of acctngFileCollectMode includes 'onRelease'. The individual values have the following meaning: 'soft' - indicates that connection data is to be collected for failed Soft PVCs/PVPs which originate or terminate at the relevant interface. 'regular' - indicates that connection data is to be collected for failed SVCs, including Soft PVCs/PVPs not originating or terminating at the relevant interface. This value may be modified at any time.")


class _AcctngFileInterval_Type(Integer32):
    """Custom type acctngFileInterval based on Integer32"""
    defaultValue = 3600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_AcctngFileInterval_Type.__name__ = "Integer32"
_AcctngFileInterval_Object = MibTableColumn
acctngFileInterval = _AcctngFileInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 11),
    _AcctngFileInterval_Type()
)
acctngFileInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileInterval.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    acctngFileInterval.setDescription("The number of seconds between the periodic collections of accounting data when the value of the corresponding instance of acctngFileCollectMode includes 'periodically'. Some agents may impose restrictions on the range of this interval. This value may be modified at any time.")


class _AcctngFileMinAge_Type(Integer32):
    """Custom type acctngFileMinAge based on Integer32"""
    defaultValue = 3600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_AcctngFileMinAge_Type.__name__ = "Integer32"
_AcctngFileMinAge_Object = MibTableColumn
acctngFileMinAge = _AcctngFileMinAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 12),
    _AcctngFileMinAge_Type()
)
acctngFileMinAge.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileMinAge.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileMinAge.setUnits("seconds")
if mibBuilder.loadTexts:
    acctngFileMinAge.setDescription("The minimum age of a connection, as used to determine the set of connections for which data is to be collected at the periodic intervals and/or when acctngFileCommand is set to 'collectNow'. The age of a connection is the elapsed time since it was last installed. When the periodic interval expires for a file or when acctngFileCommand is set to 'collectNow', accounting data is collected and stored in the file for each connection having a type matching acctngSelectionType and whose age at that time is greater than the value of acctngFileMinAge associated with the file. This value may be modified at any time.")
_AcctngFileRowStatus_Type = RowStatus
_AcctngFileRowStatus_Object = MibTableColumn
acctngFileRowStatus = _AcctngFileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 2, 1, 1, 13),
    _AcctngFileRowStatus_Type()
)
acctngFileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    acctngFileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    acctngFileRowStatus.setDescription("The status of this conceptual row. This object can not be set to 'active' until a value has been assigned to the corresponding instance of acctngFileName. Collection of data into the file does not begin until this object has the value 'active' and one or more (active) instances of acctngSelectionFile refer to it. If this value is modified once collection begins, collection into this file terminates and a new (or new version of the) file is immediately made ready for future collection (as if acctngFileCommand had been set to 'swapToNewFile'), but collection into the new (or new version of the) file does not begin until the value is subsequently set back to active.")
_AcctngInterfaceControl_ObjectIdentity = ObjectIdentity
acctngInterfaceControl = _AcctngInterfaceControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3)
)


class _AcctngAdminStatus_Type(Integer32):
    """Custom type acctngAdminStatus based on Integer32"""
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


_AcctngAdminStatus_Type.__name__ = "Integer32"
_AcctngAdminStatus_Object = MibScalar
acctngAdminStatus = _AcctngAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 1),
    _AcctngAdminStatus_Type()
)
acctngAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    acctngAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    acctngAdminStatus.setDescription("A control object to indicate the administratively desired state of the collection of accounting records across all interfaces. Modifying the value of acctngAdminStatus to 'disabled' does not remove or change the current configuration as represented by the active rows in the acctngSelectionTable, acctngFileTable and acctngInterfaceTable tables.")


class _AcctngOperStatus_Type(Integer32):
    """Custom type acctngOperStatus based on Integer32"""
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


_AcctngOperStatus_Type.__name__ = "Integer32"
_AcctngOperStatus_Object = MibScalar
acctngOperStatus = _AcctngOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 2),
    _AcctngOperStatus_Type()
)
acctngOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    acctngOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    acctngOperStatus.setDescription("A status object to indicate the operational state of the collection of accounting records across all interfaces. When the value of acctngAdminStatus is modified to be 'enabled', the value of this object will change to 'enabled' providing it is possible to begin collecting accounting records. When the value of acctngAdminStatus is modified to be 'disabled', the value of this object will change to 'disabled' as soon as the collection of accounting records has terminated.")
_AcctngProtection_Type = TestAndIncr
_AcctngProtection_Object = MibScalar
acctngProtection = _AcctngProtection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 3),
    _AcctngProtection_Type()
)
acctngProtection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    acctngProtection.setStatus("current")
if mibBuilder.loadTexts:
    acctngProtection.setDescription("A control object to protect against duplication of control commands. Over some transport/network protocols, it is possible for SNMP messages to get duplicated. Such duplication, if it occurred at just the wrong time could cause serious disruption to the collection and retrieval of accounting data, e.g., if a SNMP message setting acctngFileCommand to 'swapToNewFile' were to be duplicated, a whole file of accounting data could be lost. To protect against such duplication, a management application should retrieve the value of this object, and include in the Set operation needing protection, a variable binding which sets this object to the retrieved value.")


class _AcctngAgentMode_Type(Integer32):
    """Custom type acctngAgentMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("swapOnCommand", 1),
          ("swapOnFull", 2))
    )


_AcctngAgentMode_Type.__name__ = "Integer32"
_AcctngAgentMode_Object = MibScalar
acctngAgentMode = _AcctngAgentMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 4),
    _AcctngAgentMode_Type()
)
acctngAgentMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    acctngAgentMode.setStatus("current")
if mibBuilder.loadTexts:
    acctngAgentMode.setDescription("An indication of the behaviour mode of the agent when a file becomes full: 'swapOnCommand' - the agent does not automatically swap to a new file; rather, it discards newly collected data until a management application subsequently instructs it to swap to a new file. 'swapOnFull' - the agent terminates collection into the current file as and when that file becomes full.")
_AcctngInterfaceTable_Object = MibTable
acctngInterfaceTable = _AcctngInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 5)
)
if mibBuilder.loadTexts:
    acctngInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    acctngInterfaceTable.setDescription("A table controlling the collection of accounting data on specific interfaces of the switch.")
_AcctngInterfaceEntry_Object = MibTableRow
acctngInterfaceEntry = _AcctngInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 5, 1)
)
acctngInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    acctngInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    acctngInterfaceEntry.setDescription("An entry which controls whether accounting data is to be collected on an interface. The types of interfaces which are represented in this table is implementation-specific.")
_AcctngInterfaceEnable_Type = TruthValue
_AcctngInterfaceEnable_Object = MibTableColumn
acctngInterfaceEnable = _AcctngInterfaceEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 3, 5, 1, 1),
    _AcctngInterfaceEnable_Type()
)
acctngInterfaceEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    acctngInterfaceEnable.setStatus("current")
if mibBuilder.loadTexts:
    acctngInterfaceEnable.setDescription("Indicates whether the collection of accounting data is enabled on this interface.")
_AcctngTrapControl_ObjectIdentity = ObjectIdentity
acctngTrapControl = _AcctngTrapControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 4)
)


class _AcctngControlTrapThreshold_Type(Integer32):
    """Custom type acctngControlTrapThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 99),
    )


_AcctngControlTrapThreshold_Type.__name__ = "Integer32"
_AcctngControlTrapThreshold_Object = MibScalar
acctngControlTrapThreshold = _AcctngControlTrapThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 4, 1),
    _AcctngControlTrapThreshold_Type()
)
acctngControlTrapThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    acctngControlTrapThreshold.setStatus("current")
if mibBuilder.loadTexts:
    acctngControlTrapThreshold.setDescription("A percentage of the maximum file size at which a 'nearly- full' trap is generated. The value of 0 indicates that no 'nearly-full' trap is to be generated.")
_AcctngControlTrapEnable_Type = TruthValue
_AcctngControlTrapEnable_Object = MibScalar
acctngControlTrapEnable = _AcctngControlTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 1, 4, 2),
    _AcctngControlTrapEnable_Type()
)
acctngControlTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    acctngControlTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    acctngControlTrapEnable.setDescription("An indication of whether the acctngFileNearlyFull and acctngFileFull traps are enabled.")
_AcctngNotifications_ObjectIdentity = ObjectIdentity
acctngNotifications = _AcctngNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 3)
)
_AcctngNotifyPrefix_ObjectIdentity = ObjectIdentity
acctngNotifyPrefix = _AcctngNotifyPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 3, 0)
)
_AcctngConformance_ObjectIdentity = ObjectIdentity
acctngConformance = _AcctngConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 4)
)
_AcctngGroups_ObjectIdentity = ObjectIdentity
acctngGroups = _AcctngGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 4, 1)
)
_AcctngCompliances_ObjectIdentity = ObjectIdentity
acctngCompliances = _AcctngCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 4, 2)
)

# Managed Objects groups

acctngBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 4, 1, 1)
)
acctngBasicGroup.setObjects(
      *(("ACCOUNTING-CONTROL-MIB", "acctngSelectionSubtree"),
        ("ACCOUNTING-CONTROL-MIB", "acctngSelectionList"),
        ("ACCOUNTING-CONTROL-MIB", "acctngSelectionFile"),
        ("ACCOUNTING-CONTROL-MIB", "acctngSelectionType"),
        ("ACCOUNTING-CONTROL-MIB", "acctngSelectionRowStatus"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileName"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileNameSuffix"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileDescription"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileCommand"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileMaximumSize"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileCurrentSize"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileRowStatus"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileFormat"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileCollectMode"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileCollectFailedAttempts"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileInterval"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileMinAge"),
        ("ACCOUNTING-CONTROL-MIB", "acctngAdminStatus"),
        ("ACCOUNTING-CONTROL-MIB", "acctngOperStatus"),
        ("ACCOUNTING-CONTROL-MIB", "acctngProtection"),
        ("ACCOUNTING-CONTROL-MIB", "acctngAgentMode"),
        ("ACCOUNTING-CONTROL-MIB", "acctngInterfaceEnable"),
        ("ACCOUNTING-CONTROL-MIB", "acctngControlTrapThreshold"),
        ("ACCOUNTING-CONTROL-MIB", "acctngControlTrapEnable"))
)
if mibBuilder.loadTexts:
    acctngBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    acctngBasicGroup.setDescription("A collection of objects providing control of the basic collection of accounting data for connection-oriented networks.")


# Notification objects

acctngFileNearlyFull = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 3, 0, 1)
)
acctngFileNearlyFull.setObjects(
      *(("ACCOUNTING-CONTROL-MIB", "acctngFileName"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileMaximumSize"),
        ("ACCOUNTING-CONTROL-MIB", "acctngControlTrapThreshold"))
)
if mibBuilder.loadTexts:
    acctngFileNearlyFull.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    acctngFileNearlyFull.setDescription("An indication that the size of the file into which accounting information is currently being collected has exceeded the threshold percentage of its maximum file size. This notification is generated only at the time of the transition from not-exceeding to exceeding.")

acctngFileFull = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 3, 0, 2)
)
acctngFileFull.setObjects(
      *(("ACCOUNTING-CONTROL-MIB", "acctngFileName"),
        ("ACCOUNTING-CONTROL-MIB", "acctngFileMaximumSize"))
)
if mibBuilder.loadTexts:
    acctngFileFull.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    acctngFileFull.setDescription("An indication that the size of the file into which accounting information is currently being collected has transistioned to its maximum file size. This notification is generated at the time of the transition from not-full to full, and periodically thereafter until such time as collection of data is no longer inhibited by the file full condition.")


# Notifications groups


# Agent capabilities


# Module compliance

acctngCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 17, 4, 2, 1)
)
acctngCompliance.setObjects(
    ("ACCOUNTING-CONTROL-MIB", "acctngBasicGroup")
)
if mibBuilder.loadTexts:
    acctngCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    acctngCompliance.setDescription("The compliance statement for switches which implement the Accounting Control MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ACCOUNTING-CONTROL-MIB",
    **{"DataCollectionSubtree": DataCollectionSubtree,
       "DataCollectionList": DataCollectionList,
       "FileIndex": FileIndex,
       "accountingControlMIB": accountingControlMIB,
       "acctngMIBObjects": acctngMIBObjects,
       "acctngSelectionControl": acctngSelectionControl,
       "acctngSelectionTable": acctngSelectionTable,
       "acctngSelectionEntry": acctngSelectionEntry,
       "acctngSelectionIndex": acctngSelectionIndex,
       "acctngSelectionSubtree": acctngSelectionSubtree,
       "acctngSelectionList": acctngSelectionList,
       "acctngSelectionFile": acctngSelectionFile,
       "acctngSelectionType": acctngSelectionType,
       "acctngSelectionRowStatus": acctngSelectionRowStatus,
       "acctngFileControl": acctngFileControl,
       "acctngFileTable": acctngFileTable,
       "acctngFileEntry": acctngFileEntry,
       "acctngFileIndex": acctngFileIndex,
       "acctngFileName": acctngFileName,
       "acctngFileNameSuffix": acctngFileNameSuffix,
       "acctngFileDescription": acctngFileDescription,
       "acctngFileCommand": acctngFileCommand,
       "acctngFileMaximumSize": acctngFileMaximumSize,
       "acctngFileCurrentSize": acctngFileCurrentSize,
       "acctngFileFormat": acctngFileFormat,
       "acctngFileCollectMode": acctngFileCollectMode,
       "acctngFileCollectFailedAttempts": acctngFileCollectFailedAttempts,
       "acctngFileInterval": acctngFileInterval,
       "acctngFileMinAge": acctngFileMinAge,
       "acctngFileRowStatus": acctngFileRowStatus,
       "acctngInterfaceControl": acctngInterfaceControl,
       "acctngAdminStatus": acctngAdminStatus,
       "acctngOperStatus": acctngOperStatus,
       "acctngProtection": acctngProtection,
       "acctngAgentMode": acctngAgentMode,
       "acctngInterfaceTable": acctngInterfaceTable,
       "acctngInterfaceEntry": acctngInterfaceEntry,
       "acctngInterfaceEnable": acctngInterfaceEnable,
       "acctngTrapControl": acctngTrapControl,
       "acctngControlTrapThreshold": acctngControlTrapThreshold,
       "acctngControlTrapEnable": acctngControlTrapEnable,
       "acctngNotifications": acctngNotifications,
       "acctngNotifyPrefix": acctngNotifyPrefix,
       "acctngFileNearlyFull": acctngFileNearlyFull,
       "acctngFileFull": acctngFileFull,
       "acctngConformance": acctngConformance,
       "acctngGroups": acctngGroups,
       "acctngBasicGroup": acctngBasicGroup,
       "acctngCompliances": acctngCompliances,
       "acctngCompliance": acctngCompliance}
)
