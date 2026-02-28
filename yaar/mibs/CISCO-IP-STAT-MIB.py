# SNMP MIB module (CISCO-IP-STAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-STAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:12 2026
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
 MacAddress,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIpStatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84)
)
if mibBuilder.loadTexts:
    ciscoIpStatMIB.setRevisions(
        ("2001-12-20 23:00",
         "1997-07-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpStatMIB.setLastUpdated("200112202300Z")
if mibBuilder.loadTexts:
    ciscoIpStatMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpStatMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: ipqos-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpStatMIB.setDescription(" Cisco IP Statistics MIB - Overview This MIB incorporates objects to provide support for the Cisco IP statistics as implemented in command interfaces ip accounting [ mac-address {input | ouput } | precedence { input | ouput } ] The above CLI provides additional IP statistics categorized by precedence of IP packets, as well as the MAC address associated with IP packets. This is a supplement to those defined in OLD-CISCO-IP-MIB.my. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class PacketSource(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("input", 1),
          ("output", 2))
    )

    if mibBuilder.loadTexts:
        description = "The source of the packet the statistics is for. input statistics of the input packets. output statistics of the output packets. "


# MIB Managed Objects in the order of their OIDs

_CiscoIpStatMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpStatMIBObjects = _CiscoIpStatMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1)
)
_CipPrecedence_ObjectIdentity = ObjectIdentity
cipPrecedence = _CipPrecedence_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1)
)
_CipPrecedenceTable_Object = MibTable
cipPrecedenceTable = _CipPrecedenceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cipPrecedenceTable.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceTable.setDescription("A table of entries sorted by the precedence of IP packets. The table is created and deleted via ip accounting command line interface.")
_CipPrecedenceEntry_Object = MibTableRow
cipPrecedenceEntry = _CipPrecedenceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1, 1)
)
cipPrecedenceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-STAT-MIB", "cipPrecedenceDirection"),
    (0, "CISCO-IP-STAT-MIB", "cipPrecedenceIpPrecedence"),
)
if mibBuilder.loadTexts:
    cipPrecedenceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceEntry.setDescription("An entry in the cipPrecedenceTable is created for each IP precedence value. There are 8 precedences total.")
_CipPrecedenceDirection_Type = PacketSource
_CipPrecedenceDirection_Object = MibTableColumn
cipPrecedenceDirection = _CipPrecedenceDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1, 1, 1),
    _CipPrecedenceDirection_Type()
)
cipPrecedenceDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipPrecedenceDirection.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceDirection.setDescription("The data source for the object.")


class _CipPrecedenceIpPrecedence_Type(Integer32):
    """Custom type cipPrecedenceIpPrecedence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CipPrecedenceIpPrecedence_Type.__name__ = "Integer32"
_CipPrecedenceIpPrecedence_Object = MibTableColumn
cipPrecedenceIpPrecedence = _CipPrecedenceIpPrecedence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1, 1, 2),
    _CipPrecedenceIpPrecedence_Type()
)
cipPrecedenceIpPrecedence.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipPrecedenceIpPrecedence.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceIpPrecedence.setDescription("The ip precedence value this object is collected upon.")
_CipPrecedenceSwitchedPkts_Type = Counter32
_CipPrecedenceSwitchedPkts_Object = MibTableColumn
cipPrecedenceSwitchedPkts = _CipPrecedenceSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1, 1, 3),
    _CipPrecedenceSwitchedPkts_Type()
)
cipPrecedenceSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedPkts.setDescription("Traffic, in packets, at the cipPrecedenceIpPrecedence precedence.")
_CipPrecedenceSwitchedBytes_Type = Counter32
_CipPrecedenceSwitchedBytes_Object = MibTableColumn
cipPrecedenceSwitchedBytes = _CipPrecedenceSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 1, 1, 4),
    _CipPrecedenceSwitchedBytes_Type()
)
cipPrecedenceSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cipPrecedenceSwitchedBytes.setDescription("Traffic, in bytes, at the cipPrecedenceIpPrecedence precedence.")
_CipPrecedenceXTable_Object = MibTable
cipPrecedenceXTable = _CipPrecedenceXTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cipPrecedenceXTable.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceXTable.setDescription("This table contains additional objects for the cipPrecedenceTable.")
_CipPrecedenceXEntry_Object = MibTableRow
cipPrecedenceXEntry = _CipPrecedenceXEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cipPrecedenceXEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceXEntry.setDescription("An entry containing additional management information applicable to a particular precedence value.")
_CipPrecedenceHCSwitchedPkts_Type = Counter64
_CipPrecedenceHCSwitchedPkts_Object = MibTableColumn
cipPrecedenceHCSwitchedPkts = _CipPrecedenceHCSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 2, 1, 1),
    _CipPrecedenceHCSwitchedPkts_Type()
)
cipPrecedenceHCSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedPkts.setDescription("Traffic, in packets, at the cipPrecedenceIpPrecedence precedence. This object is the 64-bit version of cipPrecedenceSwitchedPkts.")
_CipPrecedenceHCSwitchedBytes_Type = Counter64
_CipPrecedenceHCSwitchedBytes_Object = MibTableColumn
cipPrecedenceHCSwitchedBytes = _CipPrecedenceHCSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 1, 2, 1, 2),
    _CipPrecedenceHCSwitchedBytes_Type()
)
cipPrecedenceHCSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cipPrecedenceHCSwitchedBytes.setDescription("Traffic, in bytes, at the cipPrecedenceIpPrecedence precedence. This object is the 64-bit version of cipPrecedenceSwitchedBytes.")
_CipMacIf_ObjectIdentity = ObjectIdentity
cipMacIf = _CipMacIf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2)
)
_CipMacTable_Object = MibTable
cipMacTable = _CipMacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cipMacTable.setStatus("current")
if mibBuilder.loadTexts:
    cipMacTable.setDescription("A table is created and deleted via ip accounting command line interface.")
_CipMacEntry_Object = MibTableRow
cipMacEntry = _CipMacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1, 1)
)
cipMacEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-STAT-MIB", "cipMacDirection"),
    (0, "CISCO-IP-STAT-MIB", "cipMacAddress"),
)
if mibBuilder.loadTexts:
    cipMacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipMacEntry.setDescription("An entry in the cipMacTable is created for each unique MAC address which receives/sends IP packets. Entries are deleted via the command line interface.")
_CipMacDirection_Type = PacketSource
_CipMacDirection_Object = MibTableColumn
cipMacDirection = _CipMacDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1, 1, 1),
    _CipMacDirection_Type()
)
cipMacDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipMacDirection.setStatus("current")
if mibBuilder.loadTexts:
    cipMacDirection.setDescription("The data source for the object.")
_CipMacAddress_Type = MacAddress
_CipMacAddress_Object = MibTableColumn
cipMacAddress = _CipMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1, 1, 2),
    _CipMacAddress_Type()
)
cipMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cipMacAddress.setDescription("The MAC address.")
_CipMacSwitchedPkts_Type = Counter32
_CipMacSwitchedPkts_Object = MibTableColumn
cipMacSwitchedPkts = _CipMacSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1, 1, 3),
    _CipMacSwitchedPkts_Type()
)
cipMacSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipMacSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipMacSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipMacSwitchedPkts.setDescription("The counter in packets with respect to cipMacAddress.")
_CipMacSwitchedBytes_Type = Counter32
_CipMacSwitchedBytes_Object = MibTableColumn
cipMacSwitchedBytes = _CipMacSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 1, 1, 4),
    _CipMacSwitchedBytes_Type()
)
cipMacSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipMacSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipMacSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cipMacSwitchedBytes.setDescription("The counter in bytes with respect to cipMacAddress.")
_CipMacFreeTable_Object = MibTable
cipMacFreeTable = _CipMacFreeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cipMacFreeTable.setStatus("current")
if mibBuilder.loadTexts:
    cipMacFreeTable.setDescription("A table of free space available to store new MAC address information.")
_CipMacFreeEntry_Object = MibTableRow
cipMacFreeEntry = _CipMacFreeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 2, 1)
)
cipMacFreeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-STAT-MIB", "cipMacFreeDirection"),
)
if mibBuilder.loadTexts:
    cipMacFreeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipMacFreeEntry.setDescription("The MAC free space table entry. Entry is created when Entries are created and deleted via ip accounting command line interface.")
_CipMacFreeDirection_Type = PacketSource
_CipMacFreeDirection_Object = MibTableColumn
cipMacFreeDirection = _CipMacFreeDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 2, 1, 1),
    _CipMacFreeDirection_Type()
)
cipMacFreeDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipMacFreeDirection.setStatus("current")
if mibBuilder.loadTexts:
    cipMacFreeDirection.setDescription("The data source for the object.")
_CipMacFreeCount_Type = Gauge32
_CipMacFreeCount_Object = MibTableColumn
cipMacFreeCount = _CipMacFreeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 2, 1, 2),
    _CipMacFreeCount_Type()
)
cipMacFreeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipMacFreeCount.setStatus("current")
if mibBuilder.loadTexts:
    cipMacFreeCount.setDescription("Number of items in the MAC free space.")
_CipMacXTable_Object = MibTable
cipMacXTable = _CipMacXTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cipMacXTable.setStatus("current")
if mibBuilder.loadTexts:
    cipMacXTable.setDescription("This table contains additional objects for the cipMacTable.")
_CipMacXEntry_Object = MibTableRow
cipMacXEntry = _CipMacXEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    cipMacXEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipMacXEntry.setDescription("An entry containing additional management information applicable to a particular MAC address.")
_CipMacHCSwitchedPkts_Type = Counter64
_CipMacHCSwitchedPkts_Object = MibTableColumn
cipMacHCSwitchedPkts = _CipMacHCSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 3, 1, 1),
    _CipMacHCSwitchedPkts_Type()
)
cipMacHCSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipMacHCSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cipMacHCSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cipMacHCSwitchedPkts.setDescription("The high capacity counter in packets with respect to cipMacAddress. This object is the 64-bit version of cipMacSwitchedPkts.")
_CipMacHCSwitchedBytes_Type = Counter64
_CipMacHCSwitchedBytes_Object = MibTableColumn
cipMacHCSwitchedBytes = _CipMacHCSwitchedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 1, 2, 3, 1, 2),
    _CipMacHCSwitchedBytes_Type()
)
cipMacHCSwitchedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipMacHCSwitchedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cipMacHCSwitchedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cipMacHCSwitchedBytes.setDescription("The counter in bytes with respect to cipMacAddress. This object is the 64-bit version of cipMacSwitchedBytes.")
_CiscoIpStatMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpStatMIBConformance = _CiscoIpStatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3)
)
_CiscoIpStatMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpStatMIBCompliances = _CiscoIpStatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 1)
)
_CiscoIpStatMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpStatMIBGroups = _CiscoIpStatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 2)
)
cipPrecedenceEntry.registerAugmentions(
    ("CISCO-IP-STAT-MIB",
     "cipPrecedenceXEntry")
)
cipPrecedenceXEntry.setIndexNames(*cipPrecedenceEntry.getIndexNames())
cipMacEntry.registerAugmentions(
    ("CISCO-IP-STAT-MIB",
     "cipMacXEntry")
)
cipMacXEntry.setIndexNames(*cipMacEntry.getIndexNames())

# Managed Objects groups

ciscoIpStatMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 2, 1)
)
ciscoIpStatMIBGroup.setObjects(
      *(("CISCO-IP-STAT-MIB", "cipPrecedenceSwitchedPkts"),
        ("CISCO-IP-STAT-MIB", "cipPrecedenceSwitchedBytes"),
        ("CISCO-IP-STAT-MIB", "cipMacSwitchedPkts"),
        ("CISCO-IP-STAT-MIB", "cipMacSwitchedBytes"),
        ("CISCO-IP-STAT-MIB", "cipMacFreeCount"))
)
if mibBuilder.loadTexts:
    ciscoIpStatMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpStatMIBGroup.setDescription("A collection of objects providing IP Statistics monitoring. For interfaces that operate at speeds greater than 20,000,000 bits/second, it is recommended that the HC counters in the optional compliance section be supported and used.")

ciscoIpStatHCMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 2, 2)
)
ciscoIpStatHCMIBGroup.setObjects(
      *(("CISCO-IP-STAT-MIB", "cipPrecedenceHCSwitchedPkts"),
        ("CISCO-IP-STAT-MIB", "cipPrecedenceHCSwitchedBytes"),
        ("CISCO-IP-STAT-MIB", "cipMacHCSwitchedPkts"),
        ("CISCO-IP-STAT-MIB", "cipMacHCSwitchedBytes"))
)
if mibBuilder.loadTexts:
    ciscoIpStatHCMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpStatHCMIBGroup.setDescription("A collection of objects providing IP Statistics monitoring. This is recommended for high speed (high speed interfaces transmit and receive at speeds over 20,000,000 bits/second) network interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpStatMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 1, 1)
)
ciscoIpStatMIBCompliance.setObjects(
    ("CISCO-IP-STAT-MIB", "ciscoIpStatMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoIpStatMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpStatMIBCompliance.setDescription("The compliance statement for entities which implement the IP Statistics on a Cisco router.")

ciscoIpStatMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 84, 3, 1, 2)
)
ciscoIpStatMIBComplianceRev2.setObjects(
      *(("CISCO-IP-STAT-MIB", "ciscoIpStatMIBGroup"),
        ("CISCO-IP-STAT-MIB", "ciscoIpStatHCMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpStatMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpStatMIBComplianceRev2.setDescription("The compliance statement for entities which implement the IP Statistics on a Cisco router. This deprecates ciscoIpStatMIBCompliance to provide 64-bit versions of packet and byte counter objects.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-STAT-MIB",
    **{"PacketSource": PacketSource,
       "ciscoIpStatMIB": ciscoIpStatMIB,
       "ciscoIpStatMIBObjects": ciscoIpStatMIBObjects,
       "cipPrecedence": cipPrecedence,
       "cipPrecedenceTable": cipPrecedenceTable,
       "cipPrecedenceEntry": cipPrecedenceEntry,
       "cipPrecedenceDirection": cipPrecedenceDirection,
       "cipPrecedenceIpPrecedence": cipPrecedenceIpPrecedence,
       "cipPrecedenceSwitchedPkts": cipPrecedenceSwitchedPkts,
       "cipPrecedenceSwitchedBytes": cipPrecedenceSwitchedBytes,
       "cipPrecedenceXTable": cipPrecedenceXTable,
       "cipPrecedenceXEntry": cipPrecedenceXEntry,
       "cipPrecedenceHCSwitchedPkts": cipPrecedenceHCSwitchedPkts,
       "cipPrecedenceHCSwitchedBytes": cipPrecedenceHCSwitchedBytes,
       "cipMacIf": cipMacIf,
       "cipMacTable": cipMacTable,
       "cipMacEntry": cipMacEntry,
       "cipMacDirection": cipMacDirection,
       "cipMacAddress": cipMacAddress,
       "cipMacSwitchedPkts": cipMacSwitchedPkts,
       "cipMacSwitchedBytes": cipMacSwitchedBytes,
       "cipMacFreeTable": cipMacFreeTable,
       "cipMacFreeEntry": cipMacFreeEntry,
       "cipMacFreeDirection": cipMacFreeDirection,
       "cipMacFreeCount": cipMacFreeCount,
       "cipMacXTable": cipMacXTable,
       "cipMacXEntry": cipMacXEntry,
       "cipMacHCSwitchedPkts": cipMacHCSwitchedPkts,
       "cipMacHCSwitchedBytes": cipMacHCSwitchedBytes,
       "ciscoIpStatMIBConformance": ciscoIpStatMIBConformance,
       "ciscoIpStatMIBCompliances": ciscoIpStatMIBCompliances,
       "ciscoIpStatMIBCompliance": ciscoIpStatMIBCompliance,
       "ciscoIpStatMIBComplianceRev2": ciscoIpStatMIBComplianceRev2,
       "ciscoIpStatMIBGroups": ciscoIpStatMIBGroups,
       "ciscoIpStatMIBGroup": ciscoIpStatMIBGroup,
       "ciscoIpStatHCMIBGroup": ciscoIpStatHCMIBGroup}
)
