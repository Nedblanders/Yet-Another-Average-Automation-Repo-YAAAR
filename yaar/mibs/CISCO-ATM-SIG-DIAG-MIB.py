# SNMP MIB module (CISCO-ATM-SIG-DIAG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-SIG-DIAG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:25 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

(PnniNodeId,
 PnniPortId,
 ServiceCategory) = mibBuilder.importSymbols(
    "PNNI-MIB",
    "PnniNodeId",
    "PnniPortId",
    "ServiceCategory")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoAtmSigDiagMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78)
)
if mibBuilder.loadTexts:
    ciscoAtmSigDiagMIB.setRevisions(
        ("1997-07-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmSigDiagMIB.setLastUpdated("9707280000Z")
if mibBuilder.loadTexts:
    ciscoAtmSigDiagMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmSigDiagMIB.setContactInfo(" Cisco Systems Customer Service Postal: 250 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmSigDiagMIB.setDescription("The MIB module to facilitate the diagnosis of failures of ATM Signalling requests. Through this MIB, an ATM device retains information for one, or possibly more, connection setup failure records. Each record stores information about those connection setup failures which match a set of selection criteria, such as particular Calling or Called ATM Addresses.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


# MIB Managed Objects in the order of their OIDs

_CiscoSigFailMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSigFailMIBObjects = _CiscoSigFailMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1)
)
_CsfBaseGroup_ObjectIdentity = ObjectIdentity
csfBaseGroup = _CsfBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 1)
)


class _CsfFilterControl_Type(Integer32):
    """Custom type csfFilterControl based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_CsfFilterControl_Type.__name__ = "Integer32"
_CsfFilterControl_Object = MibScalar
csfFilterControl = _CsfFilterControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 1, 1),
    _CsfFilterControl_Type()
)
csfFilterControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfFilterControl.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterControl.setDescription("This object enables or disables the call failure filtering feature in the ATM device. When this object is modified from 'enable' to 'disable' the records in the csfRecordTable are not removed but filtering is stopped in the device.")
_CsfFilterGroup_ObjectIdentity = ObjectIdentity
csfFilterGroup = _CsfFilterGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2)
)
_CsfFilterTable_Object = MibTable
csfFilterTable = _CsfFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csfFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterTable.setDescription("The table whose entries describe the filtering criteria for recording failed connection setup requests.")
_CsfFilterEntry_Object = MibTableRow
csfFilterEntry = _CsfFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1)
)
csfFilterEntry.setIndexNames(
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfFilterIndex"),
)
if mibBuilder.loadTexts:
    csfFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterEntry.setDescription("Each entry in this table corresponds to a filtering criteria based on which the rejected calls are recorded. This selection criteria is applied against all connection setup failures generated/detected at this ATM device. Only connection setup failures which match against all of the entry's criteria are recorded in the csfRecordTable. A new entry can be created by specifying a csfFilterIndex value that is currently not being used and also using an appropriate value (createAndGo or createAndWait) for the csfFilterRowStatus object. If a particular call failure matches multiple entries in the csfRecordTable then multiple entries will be created in the csfRecordTable for each of the matched entries in the csfFilterTable . An entry in the csfFilterTable could also be created via the command line interface, available on the ATM devices.")


class _CsfFilterIndex_Type(Integer32):
    """Custom type csfFilterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CsfFilterIndex_Type.__name__ = "Integer32"
_CsfFilterIndex_Object = MibTableColumn
csfFilterIndex = _CsfFilterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 1),
    _CsfFilterIndex_Type()
)
csfFilterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csfFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterIndex.setDescription("An arbitrary integer uniquely identifying a filtering criteria.")


class _CsfFilterScope_Type(Integer32):
    """Custom type csfFilterScope based on Integer32"""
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
        *(("localRejects", 1),
          ("remoteRejects", 2),
          ("allRejects", 3))
    )


_CsfFilterScope_Type.__name__ = "Integer32"
_CsfFilterScope_Object = MibTableColumn
csfFilterScope = _CsfFilterScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 2),
    _CsfFilterScope_Type()
)
csfFilterScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterScope.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterScope.setDescription("This object restricts the scope of the filter to calls which where rejected either within the system in which the filtering is in progress or to calls which were rejected on external ATM devices but transited through the device in which filtering is in progress.")


class _CsfFilterConnKind_Type(OctetString):
    """Custom type csfFilterConnKind based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_CsfFilterConnKind_Type.__name__ = "OctetString"
_CsfFilterConnKind_Object = MibTableColumn
csfFilterConnKind = _CsfFilterConnKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 3),
    _CsfFilterConnKind_Type()
)
csfFilterConnKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterConnKind.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterConnKind.setDescription("This object enables the user to track failures of soft permanent virtual channel connections, soft permanent virtual path connections, switched virtual channel connections, and/or switched virtual path connections.")


class _CsfFilterConnCastType_Type(OctetString):
    """Custom type csfFilterConnCastType based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_CsfFilterConnCastType_Type.__name__ = "OctetString"
_CsfFilterConnCastType_Object = MibTableColumn
csfFilterConnCastType = _CsfFilterConnCastType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 4),
    _CsfFilterConnCastType_Type()
)
csfFilterConnCastType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterConnCastType.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterConnCastType.setDescription("This object restricts the scope of the filter based on the type of topology of connections (point-to-point or point-to-multipoint). ")


class _CsfFilterServiceCategory_Type(OctetString):
    """Custom type csfFilterServiceCategory based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_CsfFilterServiceCategory_Type.__name__ = "OctetString"
_CsfFilterServiceCategory_Object = MibTableColumn
csfFilterServiceCategory = _CsfFilterServiceCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 5),
    _CsfFilterServiceCategory_Type()
)
csfFilterServiceCategory.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterServiceCategory.setDescription("This object restricts the scope of the filter to calls belonging to service categories represented by this object. ")


class _CsfFilterInInterface_Type(InterfaceIndexOrZero):
    """Custom type csfFilterInInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CsfFilterInInterface_Type.__name__ = "InterfaceIndexOrZero"
_CsfFilterInInterface_Object = MibTableColumn
csfFilterInInterface = _CsfFilterInInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 6),
    _CsfFilterInInterface_Type()
)
csfFilterInInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterInInterface.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterInInterface.setDescription("This object restricts the scope of the filter to calls which entered the ATM device through the port represented by this object It has the value 0, or the ifIndex value of an ATM Interface. The value zero indicates that the scope of the filter is not restricted by the incoming port. ")


class _CsfFilterOutInterface_Type(InterfaceIndexOrZero):
    """Custom type csfFilterOutInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_CsfFilterOutInterface_Type.__name__ = "InterfaceIndexOrZero"
_CsfFilterOutInterface_Object = MibTableColumn
csfFilterOutInterface = _CsfFilterOutInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 7),
    _CsfFilterOutInterface_Type()
)
csfFilterOutInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterOutInterface.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterOutInterface.setDescription("This object restricts the scope of the filter to calls which exited the ATM device through the port represented by this object It has the value 0, or the ifIndex value of an ATM Interface. The value zero indicates that the scope of the filter is not restricted by the outgoing port. To track calls failed locally in the ATM device in which the call failure tracking is in progress ,the csfFilterScope object should be used , in which case the value of this object need not be changed from its default value. ")


class _CsfFilterCause_Type(Integer32):
    """Custom type csfFilterCause based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CsfFilterCause_Type.__name__ = "Integer32"
_CsfFilterCause_Object = MibTableColumn
csfFilterCause = _CsfFilterCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 8),
    _CsfFilterCause_Type()
)
csfFilterCause.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterCause.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterCause.setReference("ATM Forum's UNI3.0/3.1 Specification. ")
if mibBuilder.loadTexts:
    csfFilterCause.setDescription("This object restricts the scope of the filter to calls which were cleared with the cause code represented by this object. The values are the same as the clear code values mentioned in the ATM forum UNI specifications.The value zero indicates that the scope of the filter is not restricted by the cause code value.")


class _CsfFilterCallingParty_Type(AtmAddr):
    """Custom type csfFilterCallingParty based on AtmAddr"""
    defaultValue = OctetString("")


_CsfFilterCallingParty_Type.__name__ = "AtmAddr"
_CsfFilterCallingParty_Object = MibTableColumn
csfFilterCallingParty = _CsfFilterCallingParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 9),
    _CsfFilterCallingParty_Type()
)
csfFilterCallingParty.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterCallingParty.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterCallingParty.setDescription("The combination of this object and the corresponding instance of csfFilterCallingPartyMask is one selection criteria for this record. To match this selection criteria, a failed connection setup must have a Calling Party Address which has the same length as, and is equal in value to csfFilterCallingParty for all bits that are 1 in the value of csfFilterCallingPartyMask. When the default value for the object is retained then the rejected call will match this filtering criteria for any calling address in the rejected call. ")


class _CsfFilterCallingPartyMask_Type(OctetString):
    """Custom type csfFilterCallingPartyMask based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CsfFilterCallingPartyMask_Type.__name__ = "OctetString"
_CsfFilterCallingPartyMask_Object = MibTableColumn
csfFilterCallingPartyMask = _CsfFilterCallingPartyMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 10),
    _CsfFilterCallingPartyMask_Type()
)
csfFilterCallingPartyMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterCallingPartyMask.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterCallingPartyMask.setDescription("The combination of this object and the corresponding instance of csfFilterCallingParty is one selection criteria for this record. To match this selection criteria, a failed connection setup must have a Calling Party Address which equals the value of csfFilterCallingParty for all bit positions identified by the value of csfFilterCallingPartyMask. If the mask value is shorter than the length of csfFilterCallingParty, then it is extended with zero bits to be the required length. If the default value for this object is retained then the rejected call will match this filtering criterion if and only if the calling address in the call matches the csfFilterCallingParty for this entry. ")


class _CsfFilterCalledParty_Type(AtmAddr):
    """Custom type csfFilterCalledParty based on AtmAddr"""
    defaultValue = OctetString("")


_CsfFilterCalledParty_Type.__name__ = "AtmAddr"
_CsfFilterCalledParty_Object = MibTableColumn
csfFilterCalledParty = _CsfFilterCalledParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 11),
    _CsfFilterCalledParty_Type()
)
csfFilterCalledParty.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterCalledParty.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterCalledParty.setDescription("The combination of this object and the corresponding instance of csfFilterCalledPartyMask is one selection criteria for this record. To match this selection criteria, a failed connection setup must have a called party address which has the same length as, and is equal in value to csfFilterCalledParty for all bits that are 1 in the value of csfFilterCalledPartyMask. When the default value for the object is retained then the rejected call will match this filtering criteria for any called address in the call. ")


class _CsfFilterCalledPartyMask_Type(OctetString):
    """Custom type csfFilterCalledPartyMask based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CsfFilterCalledPartyMask_Type.__name__ = "OctetString"
_CsfFilterCalledPartyMask_Object = MibTableColumn
csfFilterCalledPartyMask = _CsfFilterCalledPartyMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 12),
    _CsfFilterCalledPartyMask_Type()
)
csfFilterCalledPartyMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterCalledPartyMask.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterCalledPartyMask.setDescription("The combination of this object and the corresponding instance of csfFilterCalledParty is one selection criteria for this record. To match this selection criteria, a failed connection setup must have a Calling Party Address which equals the value of csfFilterCalledParty for all bit positions identified by the value of csfFilterCalledPartyMask. If the mask value is shorter than the length of csfFilterCalledParty, then it is extended with zero bits to be the required length. If the default value for this object is retained then the rejected call will match this filtering criterion if and only if the calling address in the call matches the csfFilterCallingParty for this entry. ")


class _CsfFilterMaxRecords_Type(Integer32):
    """Custom type csfFilterMaxRecords based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 214783647),
    )


_CsfFilterMaxRecords_Type.__name__ = "Integer32"
_CsfFilterMaxRecords_Object = MibTableColumn
csfFilterMaxRecords = _CsfFilterMaxRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 13),
    _CsfFilterMaxRecords_Type()
)
csfFilterMaxRecords.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterMaxRecords.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterMaxRecords.setDescription("The maximum number of entries that are desired in the csfRecordTable on behalf of this entry. The agent will not create more than this number of entries in the table,but may choose to create fewer entries in the csfRecordTable for any reason including the lack of resources. The agent will however dedicate resources for a minimum number of entries in the csfRecordTable ,to take care of temporary memory allocation failures in the system. In case of memory allocation failures the agent will utilize these dedicated resources for the creation of the new entries. If memory resource failures continue and the dedicated resources are exhausted then the records in the csfRecordTable are pruned such that the oldest entries are removed to make way for the new entries. A value '-1' will indicate no upper limit for the number of records stored. The manager can set this object to -1 if overwriting of records is not desired. The new value for this object will take effect immediately. If this object is set to a value less than the number of entries thats currently present in the csfRecordTable corresponding to this entry, then the oldest entries in the csfRecordTable will be deleted so that their number equals the new value of this object. If the value of this object is changed from -1 to any other positive value then the entries will be pruned such that only the first n records collected for this entry are retained in the csfRecordTable, n being the new value of this object. ")


class _CsfFilterAgeTimeout_Type(Integer32):
    """Custom type csfFilterAgeTimeout based on Integer32"""
    defaultValue = 600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CsfFilterAgeTimeout_Type.__name__ = "Integer32"
_CsfFilterAgeTimeout_Object = MibTableColumn
csfFilterAgeTimeout = _CsfFilterAgeTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 14),
    _CsfFilterAgeTimeout_Type()
)
csfFilterAgeTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterAgeTimeout.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterAgeTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    csfFilterAgeTimeout.setDescription("The number of seconds left for this entry to age out. On expiry of this timer filtering is disabled for this entry. The display records in the csfRecordTable corresponding to this entry are retained. When the timer expires the object will have a value zero. The management station can restart filtering for this entry by setting this object to a positive value. When the object is set to zero, filtering is stopped for this entry. When the management station modifies this object , the currently running timer,if any, is aborted and a timer is started with the new value of this object. The value '-1' will indicate an infinite timeout value. ")


class _CsfFilterPurge_Type(Integer32):
    """Custom type csfFilterPurge based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("purge", 1),
          ("noop", 2))
    )


_CsfFilterPurge_Type.__name__ = "Integer32"
_CsfFilterPurge_Object = MibTableColumn
csfFilterPurge = _CsfFilterPurge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 15),
    _CsfFilterPurge_Type()
)
csfFilterPurge.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterPurge.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterPurge.setDescription("The object provides a facility for the user to purge the records in the csfRecordTable corresponding to this entry. When the value is set to 'purge', the records in the csfRecordTable corresponding to this entry are purged. When the value is set to 'noop' no operation is performed. When read, the value 'noop' is returned.")
_CsfFilterNumMatches_Type = Counter32
_CsfFilterNumMatches_Object = MibTableColumn
csfFilterNumMatches = _CsfFilterNumMatches_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 16),
    _CsfFilterNumMatches_Type()
)
csfFilterNumMatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfFilterNumMatches.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterNumMatches.setDescription("A monotonically increasing counter to keep track of the number of call failures that matched this entry for the entire lifetime of this entry. ")
_CsfFilterRowStatus_Type = RowStatus
_CsfFilterRowStatus_Object = MibTableColumn
csfFilterRowStatus = _CsfFilterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 2, 1, 1, 17),
    _CsfFilterRowStatus_Type()
)
csfFilterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csfFilterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csfFilterRowStatus.setDescription("Indicates the status of this row. Used according to the row installation and removal conventions. This object can be used to temporarily inactivate an entry in the table. When this object is set to a value 'notInService' filtering is stopped for the corresponding row. Any records that have been stored in the csfRecordTable corresponding to this entry will not be released. Any writeable objects in the row can be modified when the row is active. All values will take effect immediately.")
_CsfRecordGroup_ObjectIdentity = ObjectIdentity
csfRecordGroup = _CsfRecordGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3)
)
_CsfRecordTable_Object = MibTable
csfRecordTable = _CsfRecordTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1)
)
if mibBuilder.loadTexts:
    csfRecordTable.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordTable.setDescription("The table in which the failures of ATM Signalling connection setup requests are recorded.")
_CsfRecordEntry_Object = MibTableRow
csfRecordEntry = _CsfRecordEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1)
)
csfRecordEntry.setIndexNames(
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfFilterIndex"),
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfRecordIndex"),
)
if mibBuilder.loadTexts:
    csfRecordEntry.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordEntry.setDescription("An entry representing one connection setup request failure record. The csfRecordFilterIndex represents the index into the csfFilterTable whose entry is the filtering criteria applied against all connection setup failures generated/detected at this ATM device. Only connection setup failures which match against all of the filtering entry's criteria are recorded in the table. There could be multiple entries for each filtering criteria. The csfFilterMaxRecords indicates the number of records to be stored for the corresponding csfFilterTable entry.")


class _CsfRecordIndex_Type(Integer32):
    """Custom type csfRecordIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CsfRecordIndex_Type.__name__ = "Integer32"
_CsfRecordIndex_Object = MibTableColumn
csfRecordIndex = _CsfRecordIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 1),
    _CsfRecordIndex_Type()
)
csfRecordIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csfRecordIndex.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordIndex.setDescription("An arbitrary integer used to distinguish between multiple records for the same filtering criteria. ")


class _CsfRecordScope_Type(Integer32):
    """Custom type csfRecordScope based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("localReject", 1),
          ("remoteReject", 2))
    )


_CsfRecordScope_Type.__name__ = "Integer32"
_CsfRecordScope_Object = MibTableColumn
csfRecordScope = _CsfRecordScope_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 2),
    _CsfRecordScope_Type()
)
csfRecordScope.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordScope.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordScope.setDescription("This object indicates the location of the call failure.")


class _CsfRecordConnKind_Type(Integer32):
    """Custom type csfRecordConnKind based on Integer32"""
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
        *(("softPvcc", 1),
          ("softPvpc", 2),
          ("switchedVcc", 3),
          ("switchedVpc", 4))
    )


_CsfRecordConnKind_Type.__name__ = "Integer32"
_CsfRecordConnKind_Object = MibTableColumn
csfRecordConnKind = _CsfRecordConnKind_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 3),
    _CsfRecordConnKind_Type()
)
csfRecordConnKind.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordConnKind.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordConnKind.setDescription("This object represents the use of call control of the rejected connection. ")


class _CsfRecordConnCastType_Type(Integer32):
    """Custom type csfRecordConnCastType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("p2p", 1),
          ("p2mp", 2))
    )


_CsfRecordConnCastType_Type.__name__ = "Integer32"
_CsfRecordConnCastType_Object = MibTableColumn
csfRecordConnCastType = _CsfRecordConnCastType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 4),
    _CsfRecordConnCastType_Type()
)
csfRecordConnCastType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordConnCastType.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordConnCastType.setDescription("This object represents the type of topology of the rejected call (point-to-point or point-to-multipoint).")


class _CsfRecordConnIndicator_Type(Integer32):
    """Custom type csfRecordConnIndicator based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("addPartyReject", 1),
          ("setupReject", 2))
    )


_CsfRecordConnIndicator_Type.__name__ = "Integer32"
_CsfRecordConnIndicator_Object = MibTableColumn
csfRecordConnIndicator = _CsfRecordConnIndicator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 5),
    _CsfRecordConnIndicator_Type()
)
csfRecordConnIndicator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordConnIndicator.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordConnIndicator.setDescription("Indicates whether this record was created due to an add party failure or a setup failure. ")
_CsfRecordServiceCategory_Type = ServiceCategory
_CsfRecordServiceCategory_Object = MibTableColumn
csfRecordServiceCategory = _CsfRecordServiceCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 6),
    _CsfRecordServiceCategory_Type()
)
csfRecordServiceCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordServiceCategory.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordServiceCategory.setDescription("This object represents the service category used by the call. ")


class _CsfRecordInInterface_Type(Integer32):
    """Custom type csfRecordInInterface based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CsfRecordInInterface_Type.__name__ = "Integer32"
_CsfRecordInInterface_Object = MibTableColumn
csfRecordInInterface = _CsfRecordInInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 7),
    _CsfRecordInInterface_Type()
)
csfRecordInInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordInInterface.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordInInterface.setDescription("The IfIndex of the incoming port on which this call was received by the ATM device.")
_CsfRecordOutInterface_Type = InterfaceIndexOrZero
_CsfRecordOutInterface_Object = MibTableColumn
csfRecordOutInterface = _CsfRecordOutInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 8),
    _CsfRecordOutInterface_Type()
)
csfRecordOutInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordOutInterface.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordOutInterface.setDescription("The IfIndex of the outgoing port ,if available, through which this call was routed to the network. The distinguished value zero indicates that the call was rejected before any outgoing interface was chosen.")


class _CsfRecordCause_Type(Integer32):
    """Custom type csfRecordCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CsfRecordCause_Type.__name__ = "Integer32"
_CsfRecordCause_Object = MibTableColumn
csfRecordCause = _CsfRecordCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 9),
    _CsfRecordCause_Type()
)
csfRecordCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCause.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCause.setReference("ATM Forum's UNI3.0/3.1 Specification. ")
if mibBuilder.loadTexts:
    csfRecordCause.setDescription("This object identifies the reason for the call failure. When a PNNI Crankback information element is included in the call clearing message, this object contains the crankback cause. In all other cases, the values are the same as the cause code values defined for the Cause information element.")


class _CsfRecordDiags_Type(OctetString):
    """Custom type csfRecordDiags based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 17),
    )


_CsfRecordDiags_Type.__name__ = "OctetString"
_CsfRecordDiags_Object = MibTableColumn
csfRecordDiags = _CsfRecordDiags_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 10),
    _CsfRecordDiags_Type()
)
csfRecordDiags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordDiags.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordDiags.setReference("ATM Forum's UNI3.0/3.1 Specification. ")
if mibBuilder.loadTexts:
    csfRecordDiags.setDescription("This object contains the contents of the diagnostics fields from the Cause information element. When the value of csfRecordCause is 49,'Quality of Service unavailable', the diagnostics are taken from the PNNI Crankback information element instead of the cause information element.")
_CsfRecordCallingParty_Type = AtmAddr
_CsfRecordCallingParty_Object = MibTableColumn
csfRecordCallingParty = _CsfRecordCallingParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 11),
    _CsfRecordCallingParty_Type()
)
csfRecordCallingParty.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCallingParty.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCallingParty.setDescription("Indicates the ATM adddress of the calling party in the rejected call.")
_CsfRecordCallingPartySubAddress_Type = AtmAddr
_CsfRecordCallingPartySubAddress_Object = MibTableColumn
csfRecordCallingPartySubAddress = _CsfRecordCallingPartySubAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 12),
    _CsfRecordCallingPartySubAddress_Type()
)
csfRecordCallingPartySubAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCallingPartySubAddress.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCallingPartySubAddress.setDescription("Indicates the ATM sub-adddress of the calling party in the rejected call. The presence of a sub address is not mandatory. If the calling sub-addresses is not present in the call then this object will have a null value.")
_CsfRecordCalledParty_Type = AtmAddr
_CsfRecordCalledParty_Object = MibTableColumn
csfRecordCalledParty = _CsfRecordCalledParty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 13),
    _CsfRecordCalledParty_Type()
)
csfRecordCalledParty.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCalledParty.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCalledParty.setDescription("Indicates the ATM address of the called party in the rejected call. ")
_CsfRecordCalledPartySubAddress_Type = AtmAddr
_CsfRecordCalledPartySubAddress_Object = MibTableColumn
csfRecordCalledPartySubAddress = _CsfRecordCalledPartySubAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 14),
    _CsfRecordCalledPartySubAddress_Type()
)
csfRecordCalledPartySubAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCalledPartySubAddress.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCalledPartySubAddress.setDescription("Indicates the ATM sub-adddress of the called party in the rejected call. The presence of a sub address is not mandatory. If the called sub-address is not present in the call then this object will have a null value.")


class _CsfRecordCrankBackTransitType_Type(Integer32):
    """Custom type csfRecordCrankBackTransitType based on Integer32"""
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
        *(("blockedIncomingPort", 1),
          ("blockedNode", 2),
          ("blockedLink", 3),
          ("noCrankBack", 4))
    )


_CsfRecordCrankBackTransitType_Type.__name__ = "Integer32"
_CsfRecordCrankBackTransitType_Object = MibTableColumn
csfRecordCrankBackTransitType = _CsfRecordCrankBackTransitType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 15),
    _CsfRecordCrankBackTransitType_Type()
)
csfRecordCrankBackTransitType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCrankBackTransitType.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCrankBackTransitType.setDescription("This object identifies the type of blockage in case of a blocked call. This object has a value 'noCrankBack' if the call was cleared without a crankback information element.")
_CsfRecordCrankBackNodeId_Type = PnniNodeId
_CsfRecordCrankBackNodeId_Object = MibTableColumn
csfRecordCrankBackNodeId = _CsfRecordCrankBackNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 16),
    _CsfRecordCrankBackNodeId_Type()
)
csfRecordCrankBackNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCrankBackNodeId.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCrankBackNodeId.setDescription("This object depends on the csfRecordCrankBackTransitType object. When that object value is 'blockedNode', csfRecordCrankBackNodeId indicates the node ID of the blocked node. When the csfRecordCrankBackTransitType object value is 'blockedLink', this object indicates the node ID of the logical node preceding the link at which the call/connection was blocked. When the csfRecordCrankBackTransitType object value is 'blockedIncomingPort' or 'noCrankBack', this object is set to null.")
_CsfRecordCrankBackPortId_Type = PnniPortId
_CsfRecordCrankBackPortId_Object = MibTableColumn
csfRecordCrankBackPortId = _CsfRecordCrankBackPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 17),
    _CsfRecordCrankBackPortId_Type()
)
csfRecordCrankBackPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCrankBackPortId.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCrankBackPortId.setDescription("When the csfRecordCrankBackTransitType object value is 'blockedLink', this object identifies a logical port of the blocked link's preceeding node identifier. The distinguished value zero indicates that no port is specified. For all values of csfRecordCrankBackTransitType other than 'blockedLink', this object is set to zero.")
_CsfRecordCrankBackSucceedingNodeId_Type = PnniNodeId
_CsfRecordCrankBackSucceedingNodeId_Object = MibTableColumn
csfRecordCrankBackSucceedingNodeId = _CsfRecordCrankBackSucceedingNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 18),
    _CsfRecordCrankBackSucceedingNodeId_Type()
)
csfRecordCrankBackSucceedingNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordCrankBackSucceedingNodeId.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordCrankBackSucceedingNodeId.setDescription("This object depends on the csfRecordCrankBackTransitType object. If the csfRecordCrankBackNodeId object value is 'blockedLink' then the value of this object will identify the logical node succeeding a link at which the call/connection was blocked. This object does not have a meaning if the call is cleared without a crankback information element and thus set to null. ")
_CsfRecordTimeStamp_Type = TimeStamp
_CsfRecordTimeStamp_Object = MibTableColumn
csfRecordTimeStamp = _CsfRecordTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 1, 1, 19),
    _CsfRecordTimeStamp_Type()
)
csfRecordTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfRecordTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    csfRecordTimeStamp.setDescription("The time at which this record entry was created.")
_CsfDtlTable_Object = MibTable
csfDtlTable = _CsfDtlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2)
)
if mibBuilder.loadTexts:
    csfDtlTable.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlTable.setDescription("The table in which the Designated Transit List (DTL)stacks (i.e., source routes) of failed calls are recorded. Each DTL identifies a source route through a single peer group. DTL's are represented as a series of logical Node IDs and logical Port IDs.")
_CsfDtlEntry_Object = MibTableRow
csfDtlEntry = _CsfDtlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2, 1)
)
csfDtlEntry.setIndexNames(
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfFilterIndex"),
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfRecordIndex"),
    (0, "CISCO-ATM-SIG-DIAG-MIB", "csfDtlEntryIndex"),
)
if mibBuilder.loadTexts:
    csfDtlEntry.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlEntry.setDescription("A segment of the DTL stack. The complete DTL stack is formed by traversing the rows of the table for which the csfFilterIndex and csfRecordIndex are the same. Level transitions are indicated using the csfDtlLinkType. Since the entries in the table are linked to the entries of the csfFilterTable ,the entries are added and removed from the table as and when the corresponding entries in the csfFilterTable are added and removed.")


class _CsfDtlEntryIndex_Type(Integer32):
    """Custom type csfDtlEntryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200),
    )


_CsfDtlEntryIndex_Type.__name__ = "Integer32"
_CsfDtlEntryIndex_Object = MibTableColumn
csfDtlEntryIndex = _CsfDtlEntryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2, 1, 1),
    _CsfDtlEntryIndex_Type()
)
csfDtlEntryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csfDtlEntryIndex.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlEntryIndex.setDescription("The index in the current DTL stack of this entry. This index represents the the order of this entry in the DTL stack.")
_CsfDtlNodeId_Type = PnniNodeId
_CsfDtlNodeId_Object = MibTableColumn
csfDtlNodeId = _CsfDtlNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2, 1, 2),
    _CsfDtlNodeId_Type()
)
csfDtlNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfDtlNodeId.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlNodeId.setDescription("Each entry in the DTL table corresponds to a node/port tuple based on which a source route through the peer group is built. This object represents the node id in the tuple ")
_CsfDtlPortId_Type = PnniPortId
_CsfDtlPortId_Object = MibTableColumn
csfDtlPortId = _CsfDtlPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2, 1, 3),
    _CsfDtlPortId_Type()
)
csfDtlPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfDtlPortId.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlPortId.setDescription("Each entry in the DTL table corresponds to a node/port tuple based on which a source route through the peer group is built. This object represents the port id in the tuple ")


class _CsfDtlLinkType_Type(Integer32):
    """Custom type csfDtlLinkType based on Integer32"""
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
        *(("invalid", 1),
          ("horizontal", 2),
          ("uplink", 3),
          ("last", 4))
    )


_CsfDtlLinkType_Type.__name__ = "Integer32"
_CsfDtlLinkType_Object = MibTableColumn
csfDtlLinkType = _CsfDtlLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 1, 3, 2, 1, 4),
    _CsfDtlLinkType_Type()
)
csfDtlLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfDtlLinkType.setStatus("current")
if mibBuilder.loadTexts:
    csfDtlLinkType.setDescription("The type of link out from the node identified by csfDtlNodeId. This is well defined even if the specific port is not specified. A value 'horizontal' indicates a normal link within the containing peer group. A value 'uplink' indicates a link going up a level. A value 'last' indicates that this is the last entry in the DTL stack. 'invalid' indicates an invalid link.")
_CiscoSigFailMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSigFailMIBConformance = _CiscoSigFailMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3)
)
_CiscoSigFailMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSigFailMIBCompliances = _CiscoSigFailMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3, 1)
)
_CiscoSigFailMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSigFailMIBGroups = _CiscoSigFailMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3, 2)
)

# Managed Objects groups

ciscoSigFailGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3, 2, 1)
)
ciscoSigFailGeneralGroup.setObjects(
    ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterControl")
)
if mibBuilder.loadTexts:
    ciscoSigFailGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSigFailGeneralGroup.setDescription("A collection of objects which help in diagnosing ATM signalling failures.")

ciscoSigFailMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3, 2, 2)
)
ciscoSigFailMIBGroup.setObjects(
      *(("CISCO-ATM-SIG-DIAG-MIB", "csfFilterScope"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterConnKind"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterConnCastType"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterServiceCategory"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterInInterface"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterOutInterface"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterCause"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterCallingParty"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterCallingPartyMask"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterCalledParty"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterCalledPartyMask"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterMaxRecords"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterAgeTimeout"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterPurge"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterNumMatches"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfFilterRowStatus"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordScope"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordConnKind"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordConnCastType"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordConnIndicator"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordServiceCategory"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordInInterface"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordOutInterface"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCause"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordDiags"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCallingParty"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCallingPartySubAddress"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCalledParty"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCalledPartySubAddress"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCrankBackTransitType"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCrankBackNodeId"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCrankBackSucceedingNodeId"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordCrankBackPortId"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfRecordTimeStamp"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfDtlNodeId"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfDtlPortId"),
        ("CISCO-ATM-SIG-DIAG-MIB", "csfDtlLinkType"))
)
if mibBuilder.loadTexts:
    ciscoSigFailMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSigFailMIBGroup.setDescription("A collection of objects which help in diagnosing ATM signalling failures.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSigFailMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 78, 3, 1, 1)
)
ciscoSigFailMIBCompliance.setObjects(
      *(("CISCO-ATM-SIG-DIAG-MIB", "ciscoSigFailGeneralGroup"),
        ("CISCO-ATM-SIG-DIAG-MIB", "ciscoSigFailMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoSigFailMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSigFailMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco ATM Signalling Diagnostic MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-SIG-DIAG-MIB",
    **{"AtmAddr": AtmAddr,
       "ciscoAtmSigDiagMIB": ciscoAtmSigDiagMIB,
       "ciscoSigFailMIBObjects": ciscoSigFailMIBObjects,
       "csfBaseGroup": csfBaseGroup,
       "csfFilterControl": csfFilterControl,
       "csfFilterGroup": csfFilterGroup,
       "csfFilterTable": csfFilterTable,
       "csfFilterEntry": csfFilterEntry,
       "csfFilterIndex": csfFilterIndex,
       "csfFilterScope": csfFilterScope,
       "csfFilterConnKind": csfFilterConnKind,
       "csfFilterConnCastType": csfFilterConnCastType,
       "csfFilterServiceCategory": csfFilterServiceCategory,
       "csfFilterInInterface": csfFilterInInterface,
       "csfFilterOutInterface": csfFilterOutInterface,
       "csfFilterCause": csfFilterCause,
       "csfFilterCallingParty": csfFilterCallingParty,
       "csfFilterCallingPartyMask": csfFilterCallingPartyMask,
       "csfFilterCalledParty": csfFilterCalledParty,
       "csfFilterCalledPartyMask": csfFilterCalledPartyMask,
       "csfFilterMaxRecords": csfFilterMaxRecords,
       "csfFilterAgeTimeout": csfFilterAgeTimeout,
       "csfFilterPurge": csfFilterPurge,
       "csfFilterNumMatches": csfFilterNumMatches,
       "csfFilterRowStatus": csfFilterRowStatus,
       "csfRecordGroup": csfRecordGroup,
       "csfRecordTable": csfRecordTable,
       "csfRecordEntry": csfRecordEntry,
       "csfRecordIndex": csfRecordIndex,
       "csfRecordScope": csfRecordScope,
       "csfRecordConnKind": csfRecordConnKind,
       "csfRecordConnCastType": csfRecordConnCastType,
       "csfRecordConnIndicator": csfRecordConnIndicator,
       "csfRecordServiceCategory": csfRecordServiceCategory,
       "csfRecordInInterface": csfRecordInInterface,
       "csfRecordOutInterface": csfRecordOutInterface,
       "csfRecordCause": csfRecordCause,
       "csfRecordDiags": csfRecordDiags,
       "csfRecordCallingParty": csfRecordCallingParty,
       "csfRecordCallingPartySubAddress": csfRecordCallingPartySubAddress,
       "csfRecordCalledParty": csfRecordCalledParty,
       "csfRecordCalledPartySubAddress": csfRecordCalledPartySubAddress,
       "csfRecordCrankBackTransitType": csfRecordCrankBackTransitType,
       "csfRecordCrankBackNodeId": csfRecordCrankBackNodeId,
       "csfRecordCrankBackPortId": csfRecordCrankBackPortId,
       "csfRecordCrankBackSucceedingNodeId": csfRecordCrankBackSucceedingNodeId,
       "csfRecordTimeStamp": csfRecordTimeStamp,
       "csfDtlTable": csfDtlTable,
       "csfDtlEntry": csfDtlEntry,
       "csfDtlEntryIndex": csfDtlEntryIndex,
       "csfDtlNodeId": csfDtlNodeId,
       "csfDtlPortId": csfDtlPortId,
       "csfDtlLinkType": csfDtlLinkType,
       "ciscoSigFailMIBConformance": ciscoSigFailMIBConformance,
       "ciscoSigFailMIBCompliances": ciscoSigFailMIBCompliances,
       "ciscoSigFailMIBCompliance": ciscoSigFailMIBCompliance,
       "ciscoSigFailMIBGroups": ciscoSigFailMIBGroups,
       "ciscoSigFailGeneralGroup": ciscoSigFailGeneralGroup,
       "ciscoSigFailMIBGroup": ciscoSigFailMIBGroup}
)
