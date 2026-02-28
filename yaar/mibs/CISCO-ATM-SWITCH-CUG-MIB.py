# SNMP MIB module (CISCO-ATM-SWITCH-CUG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-SWITCH-CUG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:28 2026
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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

csCugMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 89)
)
if mibBuilder.loadTexts:
    csCugMIB.setLastUpdated("9707070000Z")
if mibBuilder.loadTexts:
    csCugMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    csCugMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    csCugMIB.setDescription("This MIB module is for closed user group support (virtual private networks).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CsCugInterlockCode(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(24, 24),
    )

    if mibBuilder.loadTexts:
        description = "A Closed User Group Interlock Code. It is either a 4-octet long International Cug Interlock Code or a 24-octet long Global Cug Interlock Code which has two parts to it. The first part is 20 byte ATM NSAP address and the second part is a 4 byte CUG ID. For example the global interlock code could be represented as 390091845600000061706be6010061805aabcd0012345678 |------- ATM ADDRESS ------------------|-CUG ID-| "
    if mibBuilder.loadTexts:
        reference = "Atm Forum Contribution 96-1347."


class Unsigned32(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This data type is used to represent an unsigned 32-bit integer. We use it until a replacement for UInteger32 is determined."


# MIB Managed Objects in the order of their OIDs

_CsCugMIBObjects_ObjectIdentity = ObjectIdentity
csCugMIBObjects = _CsCugMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1)
)
_CsCugInterlockCodeTable_Object = MibTable
csCugInterlockCodeTable = _CsCugInterlockCodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 1)
)
if mibBuilder.loadTexts:
    csCugInterlockCodeTable.setStatus("current")
if mibBuilder.loadTexts:
    csCugInterlockCodeTable.setDescription("The CUG interlock code alias Table. Entries in this table can be created and deleted by setting the csCugInterlockCodeRowStatus object to appropriate values. This table maps the interlock code to an alias name. Table entries cannot be deleted if the entries in this table are being used in csCugTable.")
_CsCugInterlockCodeEntry_Object = MibTableRow
csCugInterlockCodeEntry = _CsCugInterlockCodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 1, 1)
)
csCugInterlockCodeEntry.setIndexNames(
    (0, "CISCO-ATM-SWITCH-CUG-MIB", "csCugInterlockCode"),
)
if mibBuilder.loadTexts:
    csCugInterlockCodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    csCugInterlockCodeEntry.setDescription("An entry in the cug interlock code table.")
_CsCugInterlockCode_Type = CsCugInterlockCode
_CsCugInterlockCode_Object = MibTableColumn
csCugInterlockCode = _CsCugInterlockCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 1, 1, 1),
    _CsCugInterlockCode_Type()
)
csCugInterlockCode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csCugInterlockCode.setStatus("current")
if mibBuilder.loadTexts:
    csCugInterlockCode.setDescription("The Address to be aliased.")


class _CsCugInterlockCodeAliasName_Type(DisplayString):
    """Custom type csCugInterlockCodeAliasName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_CsCugInterlockCodeAliasName_Type.__name__ = "DisplayString"
_CsCugInterlockCodeAliasName_Object = MibTableColumn
csCugInterlockCodeAliasName = _CsCugInterlockCodeAliasName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 1, 1, 2),
    _CsCugInterlockCodeAliasName_Type()
)
csCugInterlockCodeAliasName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugInterlockCodeAliasName.setStatus("current")
if mibBuilder.loadTexts:
    csCugInterlockCodeAliasName.setDescription("The alias name for a CUG interlock code.")
_CsCugInterlockCodeRowStatus_Type = RowStatus
_CsCugInterlockCodeRowStatus_Object = MibTableColumn
csCugInterlockCodeRowStatus = _CsCugInterlockCodeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 1, 1, 3),
    _CsCugInterlockCodeRowStatus_Type()
)
csCugInterlockCodeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugInterlockCodeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csCugInterlockCodeRowStatus.setDescription("To create, delete a row. Existing rows can be modified/deleted when the row is active providing this alias is not referenced by any entries in the csCugTable.")
_CsCugIfTable_Object = MibTable
csCugIfTable = _CsCugIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2)
)
if mibBuilder.loadTexts:
    csCugIfTable.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfTable.setDescription("A table to define an interface as an access interface.")
_CsCugIfEntry_Object = MibTableRow
csCugIfEntry = _CsCugIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2, 1)
)
csCugIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csCugIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfEntry.setDescription("An entry in this table must be created in order to enable the screening of closed user group calls and enable the barring of transmission of CUG interlock codes across the interface. Closed user group calls are screened by looking up csCugTable.")


class _CsCugIfAccessEnable_Type(TruthValue):
    """Custom type csCugIfAccessEnable based on TruthValue"""
    defaultValue = 1


_CsCugIfAccessEnable_Type.__name__ = "TruthValue"
_CsCugIfAccessEnable_Object = MibTableColumn
csCugIfAccessEnable = _CsCugIfAccessEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2, 1, 1),
    _CsCugIfAccessEnable_Type()
)
csCugIfAccessEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugIfAccessEnable.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfAccessEnable.setDescription("If the value is true, enables CUG service on the interface. When the value is false, CUG service on the interface will be disabled and no screening of CUGs will be done.")


class _CsCugIfPermitUnknownCugsToUser_Type(TruthValue):
    """Custom type csCugIfPermitUnknownCugsToUser based on TruthValue"""
    defaultValue = 2


_CsCugIfPermitUnknownCugsToUser_Type.__name__ = "TruthValue"
_CsCugIfPermitUnknownCugsToUser_Object = MibTableColumn
csCugIfPermitUnknownCugsToUser = _CsCugIfPermitUnknownCugsToUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2, 1, 2),
    _CsCugIfPermitUnknownCugsToUser_Type()
)
csCugIfPermitUnknownCugsToUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsToUser.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsToUser.setReference("ITU Specification Q.2955.1 section 1.3")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsToUser.setDescription("This maps to incoming access of the ITU spec. This object takes effect when csCugIfAccessEnable is true. If the value is true, allows calls with unknown cug interlock code or non-cug calls to be forwarded to the user. If the value is false, calls from unknown CUGs will not be forwarded to the user. If csCugIfAccessEnable is false this object will be ignored.")


class _CsCugIfPermitUnknownCugsFromUser_Type(Integer32):
    """Custom type csCugIfPermitUnknownCugsFromUser based on Integer32"""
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
        *(("deny", 1),
          ("permitPerCall", 2),
          ("permitPermanently", 3))
    )


_CsCugIfPermitUnknownCugsFromUser_Type.__name__ = "Integer32"
_CsCugIfPermitUnknownCugsFromUser_Object = MibTableColumn
csCugIfPermitUnknownCugsFromUser = _CsCugIfPermitUnknownCugsFromUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2, 1, 3),
    _CsCugIfPermitUnknownCugsFromUser_Type()
)
csCugIfPermitUnknownCugsFromUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsFromUser.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsFromUser.setReference("ITU Specification Q.2955.1 section 1.3")
if mibBuilder.loadTexts:
    csCugIfPermitUnknownCugsFromUser.setDescription("This maps to outgoing access of the ITU spec. This object takes effect when csCugIfAccessEnable is true. If the value is deny, do not permit calls to other CUGs. If the value is permitPerCall, use cug index from user and calls to other CUGs will be permitted. If the value is permitPermanently, use preferential CUG for calls from user and calls to other CUGs will be permitted.")
_CsCugIfRowStatus_Type = RowStatus
_CsCugIfRowStatus_Object = MibTableColumn
csCugIfRowStatus = _CsCugIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 2, 1, 4),
    _CsCugIfRowStatus_Type()
)
csCugIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csCugIfRowStatus.setDescription("The status of this conceptual row. The value of the columnar objects in this row may be modified even while the row status is 'active'.")
_CsCugTable_Object = MibTable
csCugTable = _CsCugTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3)
)
if mibBuilder.loadTexts:
    csCugTable.setStatus("current")
if mibBuilder.loadTexts:
    csCugTable.setDescription("A list of Closed User Group (CUG) definitions on the interfaces of the switch. Entries in this table may be created and deleted by SNMP. Each entry represents membership of an interface in a CUG. An interface may have several CUGs, but only one 'preferential' CUG. CUG membership takes effect only when the interface is configured as an access interface i.e., has an entry in the csCugIfTable and that entry's csCugIfAccessEnable == true.")
_CsCugEntry_Object = MibTableRow
csCugEntry = _CsCugEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1)
)
csCugEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-SWITCH-CUG-MIB", "csCugInterlockCode"),
)
if mibBuilder.loadTexts:
    csCugEntry.setStatus("current")
if mibBuilder.loadTexts:
    csCugEntry.setDescription("An entry identifying an interface's membership in a CUG.")


class _CsCugIndex_Type(Unsigned32):
    """Custom type csCugIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CsCugIndex_Type.__name__ = "Unsigned32"
_CsCugIndex_Object = MibTableColumn
csCugIndex = _CsCugIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1, 1),
    _CsCugIndex_Type()
)
csCugIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugIndex.setStatus("current")
if mibBuilder.loadTexts:
    csCugIndex.setReference("ITU Specification Q.2955.1 section 1.3")
if mibBuilder.loadTexts:
    csCugIndex.setDescription("This maps to cug index of ITU spec. For each interface, there is a unique cug index for each interlock code. This object is valid only when CUGs are supported on a per-call basis.")


class _CsCugPreferential_Type(TruthValue):
    """Custom type csCugPreferential based on TruthValue"""
    defaultValue = 2


_CsCugPreferential_Type.__name__ = "TruthValue"
_CsCugPreferential_Object = MibTableColumn
csCugPreferential = _CsCugPreferential_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1, 2),
    _CsCugPreferential_Type()
)
csCugPreferential.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugPreferential.setStatus("current")
if mibBuilder.loadTexts:
    csCugPreferential.setDescription("Indicates if this is a preferential CUG. A value of false means non-preferred CUG. There can be at most one preferential CUG on an interface. When a preferential cug exists, this object has to be set to false before another CUG can become a preferential CUG. For e.g., if CUG X is the preferential CUG and CUG Y has to take the role of preferential CUG, change CUG X to be non-preferential by modifying this object to false and make CUG Y the preferential CUG by modifying this object to true.")


class _CsCugDenySameGroupToUser_Type(TruthValue):
    """Custom type csCugDenySameGroupToUser based on TruthValue"""
    defaultValue = 2


_CsCugDenySameGroupToUser_Type.__name__ = "TruthValue"
_CsCugDenySameGroupToUser_Object = MibTableColumn
csCugDenySameGroupToUser = _CsCugDenySameGroupToUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1, 3),
    _CsCugDenySameGroupToUser_Type()
)
csCugDenySameGroupToUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugDenySameGroupToUser.setStatus("current")
if mibBuilder.loadTexts:
    csCugDenySameGroupToUser.setReference("ITU Specification Q.2955.1 section 1.3")
if mibBuilder.loadTexts:
    csCugDenySameGroupToUser.setDescription("This applies to members of the same closed user group. This object maps to incoming-calls-barred in ITU spec. At the destination interface if this is true and the call was made by a member of the same CUG, the call will rejected.")


class _CsCugDenySameGroupFromUser_Type(TruthValue):
    """Custom type csCugDenySameGroupFromUser based on TruthValue"""
    defaultValue = 2


_CsCugDenySameGroupFromUser_Type.__name__ = "TruthValue"
_CsCugDenySameGroupFromUser_Object = MibTableColumn
csCugDenySameGroupFromUser = _CsCugDenySameGroupFromUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1, 4),
    _CsCugDenySameGroupFromUser_Type()
)
csCugDenySameGroupFromUser.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugDenySameGroupFromUser.setStatus("current")
if mibBuilder.loadTexts:
    csCugDenySameGroupFromUser.setReference("ITU Specification Q.2955.1 section 1.3")
if mibBuilder.loadTexts:
    csCugDenySameGroupFromUser.setDescription("This applies to members of the same closed user group at the originating interface. This object maps to outgoing-calls-barred in the ITU specification. Setting an entry's csCugDenySameGroupFromUser to true when the entry's csCugPreferential is true will result in error. When csCugDenySameGroupFromUser is set to false and a preferential cug is defined on the interface, by default the call will be forwarded with the interlock code of the preferential cug.")
_CsCugRowStatus_Type = RowStatus
_CsCugRowStatus_Object = MibTableColumn
csCugRowStatus = _CsCugRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 1, 3, 1, 5),
    _CsCugRowStatus_Type()
)
csCugRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csCugRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csCugRowStatus.setDescription("The status of this conceptual row. The value of the columnar objects in this row may be modified even while the row status is 'active'. Modifications will affect new calls. Existing calls are not affected.")
_CsCugMIBConformance_ObjectIdentity = ObjectIdentity
csCugMIBConformance = _CsCugMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 3)
)
_CsCugMIBCompliances_ObjectIdentity = ObjectIdentity
csCugMIBCompliances = _CsCugMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 3, 1)
)
_CsCugMIBGroups_ObjectIdentity = ObjectIdentity
csCugMIBGroups = _CsCugMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 3, 2)
)

# Managed Objects groups

csCugMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 3, 2, 1)
)
csCugMIBGroup.setObjects(
      *(("CISCO-ATM-SWITCH-CUG-MIB", "csCugInterlockCodeAliasName"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugInterlockCodeRowStatus"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugIfAccessEnable"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugIfPermitUnknownCugsToUser"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugIfPermitUnknownCugsFromUser"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugIfRowStatus"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugIndex"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugPreferential"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugDenySameGroupToUser"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugDenySameGroupFromUser"),
        ("CISCO-ATM-SWITCH-CUG-MIB", "csCugRowStatus"))
)
if mibBuilder.loadTexts:
    csCugMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    csCugMIBGroup.setDescription("A collection of objects for managing Closed User Groups.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

csCugMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 89, 3, 1, 1)
)
csCugMIBCompliance.setObjects(
    ("CISCO-ATM-SWITCH-CUG-MIB", "csCugMIBGroup")
)
if mibBuilder.loadTexts:
    csCugMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csCugMIBCompliance.setDescription("The compliance statement for the Cisco ATM CUG MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-SWITCH-CUG-MIB",
    **{"CsCugInterlockCode": CsCugInterlockCode,
       "Unsigned32": Unsigned32,
       "csCugMIB": csCugMIB,
       "csCugMIBObjects": csCugMIBObjects,
       "csCugInterlockCodeTable": csCugInterlockCodeTable,
       "csCugInterlockCodeEntry": csCugInterlockCodeEntry,
       "csCugInterlockCode": csCugInterlockCode,
       "csCugInterlockCodeAliasName": csCugInterlockCodeAliasName,
       "csCugInterlockCodeRowStatus": csCugInterlockCodeRowStatus,
       "csCugIfTable": csCugIfTable,
       "csCugIfEntry": csCugIfEntry,
       "csCugIfAccessEnable": csCugIfAccessEnable,
       "csCugIfPermitUnknownCugsToUser": csCugIfPermitUnknownCugsToUser,
       "csCugIfPermitUnknownCugsFromUser": csCugIfPermitUnknownCugsFromUser,
       "csCugIfRowStatus": csCugIfRowStatus,
       "csCugTable": csCugTable,
       "csCugEntry": csCugEntry,
       "csCugIndex": csCugIndex,
       "csCugPreferential": csCugPreferential,
       "csCugDenySameGroupToUser": csCugDenySameGroupToUser,
       "csCugDenySameGroupFromUser": csCugDenySameGroupFromUser,
       "csCugRowStatus": csCugRowStatus,
       "csCugMIBConformance": csCugMIBConformance,
       "csCugMIBCompliances": csCugMIBCompliances,
       "csCugMIBCompliance": csCugMIBCompliance,
       "csCugMIBGroups": csCugMIBGroups,
       "csCugMIBGroup": csCugMIBGroup}
)
