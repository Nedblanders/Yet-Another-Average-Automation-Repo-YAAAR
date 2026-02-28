# SNMP MIB module (CISCO-ATM-SWITCH-ADDR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-SWITCH-ADDR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:27 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtmSwAddrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 51)
)
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIB.setRevisions(
        ("1996-01-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIB.setLastUpdated("9601100000Z")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIB.setDescription("ATM Switch address MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(13, 13),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: network prefix (13 octets), and NSAP (20 octets)."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmSwAddrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmSwAddrMIBObjects = _CiscoAtmSwAddrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1)
)
_CiscoAtmSwAddrTable_Object = MibTable
ciscoAtmSwAddrTable = _CiscoAtmSwAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmSwAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrTable.setDescription("This table contains an address list on a per switch basis.")
_CiscoAtmSwAddrEntry_Object = MibTableRow
ciscoAtmSwAddrEntry = _CiscoAtmSwAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1, 1, 1)
)
ciscoAtmSwAddrEntry.setIndexNames(
    (0, "CISCO-ATM-SWITCH-ADDR-MIB", "ciscoAtmSwAddrIndex"),
)
if mibBuilder.loadTexts:
    ciscoAtmSwAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrEntry.setDescription("An entry in the ciscoAtmSwAddrTable.")


class _CiscoAtmSwAddrIndex_Type(Integer32):
    """Custom type ciscoAtmSwAddrIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CiscoAtmSwAddrIndex_Type.__name__ = "Integer32"
_CiscoAtmSwAddrIndex_Object = MibTableColumn
ciscoAtmSwAddrIndex = _CiscoAtmSwAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1, 1, 1, 1),
    _CiscoAtmSwAddrIndex_Type()
)
ciscoAtmSwAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrIndex.setDescription("A sequence number when address gets created. 1 is the primary address. This is dense table and this index will be re-sequenced when a entry get deleted and it can only create new entry when append in the end of table.")
_CiscoAtmSwAddrAddress_Type = AtmAddr
_CiscoAtmSwAddrAddress_Object = MibTableColumn
ciscoAtmSwAddrAddress = _CiscoAtmSwAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1, 1, 1, 2),
    _CiscoAtmSwAddrAddress_Type()
)
ciscoAtmSwAddrAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrAddress.setDescription("A valid address for a given switch.")
_CiscoAtmSwAddrRowStatus_Type = RowStatus
_CiscoAtmSwAddrRowStatus_Object = MibTableColumn
ciscoAtmSwAddrRowStatus = _CiscoAtmSwAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 1, 1, 1, 3),
    _CiscoAtmSwAddrRowStatus_Type()
)
ciscoAtmSwAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmSwAddrRowStatus.setDescription("This object is used to create and delete rows in the ciscoAtmSwAddrTable.")
_CiscoAtmSwAddrMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmSwAddrMIBConformance = _CiscoAtmSwAddrMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 3)
)
_CiscoAtmSwAddrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmSwAddrMIBCompliances = _CiscoAtmSwAddrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 3, 1)
)
_CiscoAtmSwAddrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmSwAddrMIBGroups = _CiscoAtmSwAddrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 3, 2)
)

# Managed Objects groups

ciscoAtmSwAddrMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 3, 2, 1)
)
ciscoAtmSwAddrMIBGroup.setObjects(
      *(("CISCO-ATM-SWITCH-ADDR-MIB", "ciscoAtmSwAddrAddress"),
        ("CISCO-ATM-SWITCH-ADDR-MIB", "ciscoAtmSwAddrRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIBGroup.setStatus("current")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmSwAddrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 51, 3, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmSwAddrMIBCompliance.setDescription("The compliance statement for the Cisco ATM switch address group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-SWITCH-ADDR-MIB",
    **{"AtmAddr": AtmAddr,
       "ciscoAtmSwAddrMIB": ciscoAtmSwAddrMIB,
       "ciscoAtmSwAddrMIBObjects": ciscoAtmSwAddrMIBObjects,
       "ciscoAtmSwAddrTable": ciscoAtmSwAddrTable,
       "ciscoAtmSwAddrEntry": ciscoAtmSwAddrEntry,
       "ciscoAtmSwAddrIndex": ciscoAtmSwAddrIndex,
       "ciscoAtmSwAddrAddress": ciscoAtmSwAddrAddress,
       "ciscoAtmSwAddrRowStatus": ciscoAtmSwAddrRowStatus,
       "ciscoAtmSwAddrMIBConformance": ciscoAtmSwAddrMIBConformance,
       "ciscoAtmSwAddrMIBCompliances": ciscoAtmSwAddrMIBCompliances,
       "ciscoAtmSwAddrMIBCompliance": ciscoAtmSwAddrMIBCompliance,
       "ciscoAtmSwAddrMIBGroups": ciscoAtmSwAddrMIBGroups,
       "ciscoAtmSwAddrMIBGroup": ciscoAtmSwAddrMIBGroup}
)
