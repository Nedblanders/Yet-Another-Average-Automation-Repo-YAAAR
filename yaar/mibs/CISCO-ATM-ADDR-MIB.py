# SNMP MIB module (CISCO-ATM-ADDR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-ADDR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:52 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtmAddrMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 12)
)
if mibBuilder.loadTexts:
    ciscoAtmAddrMIB.setRevisions(
        ("1996-05-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmAddrMIB.setLastUpdated("9605060000Z")
if mibBuilder.loadTexts:
    ciscoAtmAddrMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmAddrMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmAddrMIB.setDescription("ATM address MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



class AtmAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(13, 13),
        ValueSizeConstraint(20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The ATM address used by the network entity. The address types are: no address (0 octets), E.164 (8 octets), network prefix (13 octets), and NSAP (20 octets). Note: The E.164 address is encoded in BCD format."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmAddrMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmAddrMIBObjects = _CiscoAtmAddrMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 1)
)
_CiscoAtmIfAdminAddrTable_Object = MibTable
ciscoAtmIfAdminAddrTable = _CiscoAtmIfAdminAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrTable.setDescription("This table contains an address list on a per interface basis. This table only applies to switches or networks and only for interfaces that have more than one address assigned.")
_CiscoAtmIfAdminAddrEntry_Object = MibTableRow
ciscoAtmIfAdminAddrEntry = _CiscoAtmIfAdminAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 1, 1, 1)
)
ciscoAtmIfAdminAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-ADDR-MIB", "ciscoAtmIfAdminAddrAddress"),
)
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrEntry.setDescription("An entry in the CiscoAtmIfAdminAddrTable.")
_CiscoAtmIfAdminAddrAddress_Type = AtmAddr
_CiscoAtmIfAdminAddrAddress_Object = MibTableColumn
ciscoAtmIfAdminAddrAddress = _CiscoAtmIfAdminAddrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 1, 1, 1, 1),
    _CiscoAtmIfAdminAddrAddress_Type()
)
ciscoAtmIfAdminAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrAddress.setDescription("A valid address for a given switch or network interface.")
_CiscoAtmIfAdminAddrRowStatus_Type = RowStatus
_CiscoAtmIfAdminAddrRowStatus_Object = MibTableColumn
ciscoAtmIfAdminAddrRowStatus = _CiscoAtmIfAdminAddrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 1, 1, 1, 2),
    _CiscoAtmIfAdminAddrRowStatus_Type()
)
ciscoAtmIfAdminAddrRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrRowStatus.setDescription("This object is used to create and delete rows in the atmIfAdminAddrTable.")
_CiscoAtmIfAdminAddrMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmIfAdminAddrMIBConformance = _CiscoAtmIfAdminAddrMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 3)
)
_CiscoAtmIfAdminAddrMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmIfAdminAddrMIBCompliances = _CiscoAtmIfAdminAddrMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 3, 1)
)
_CiscoAtmIfAdminAddrMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmIfAdminAddrMIBGroups = _CiscoAtmIfAdminAddrMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 3, 2)
)

# Managed Objects groups

ciscoAtmIfAdminAddrMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 3, 2, 1)
)
ciscoAtmIfAdminAddrMIBGroup.setObjects(
    ("CISCO-ATM-ADDR-MIB", "ciscoAtmIfAdminAddrRowStatus")
)
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrMIBGroup.setDescription("This object is used to create and delete rows in the atmIfAdminAddrTable.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmIfAdminAddrMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 12, 3, 1, 1)
)
ciscoAtmIfAdminAddrMIBCompliance.setObjects(
    ("CISCO-ATM-ADDR-MIB", "ciscoAtmIfAdminAddrMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmIfAdminAddrMIBCompliance.setDescription("The compliance statement for the Cisco ATM address group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-ADDR-MIB",
    **{"AtmAddr": AtmAddr,
       "ciscoAtmAddrMIB": ciscoAtmAddrMIB,
       "ciscoAtmAddrMIBObjects": ciscoAtmAddrMIBObjects,
       "ciscoAtmIfAdminAddrTable": ciscoAtmIfAdminAddrTable,
       "ciscoAtmIfAdminAddrEntry": ciscoAtmIfAdminAddrEntry,
       "ciscoAtmIfAdminAddrAddress": ciscoAtmIfAdminAddrAddress,
       "ciscoAtmIfAdminAddrRowStatus": ciscoAtmIfAdminAddrRowStatus,
       "ciscoAtmIfAdminAddrMIBConformance": ciscoAtmIfAdminAddrMIBConformance,
       "ciscoAtmIfAdminAddrMIBCompliances": ciscoAtmIfAdminAddrMIBCompliances,
       "ciscoAtmIfAdminAddrMIBCompliance": ciscoAtmIfAdminAddrMIBCompliance,
       "ciscoAtmIfAdminAddrMIBGroups": ciscoAtmIfAdminAddrMIBGroups,
       "ciscoAtmIfAdminAddrMIBGroup": ciscoAtmIfAdminAddrMIBGroup}
)
