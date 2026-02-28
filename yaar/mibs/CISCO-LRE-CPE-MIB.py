# SNMP MIB module (CISCO-LRE-CPE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LRE-CPE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:20 2026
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

(dot1dTpFdbAddress,) = mibBuilder.importSymbols(
    "BRIDGE-MIB",
    "dot1dTpFdbAddress")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLreCpeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340)
)
if mibBuilder.loadTexts:
    ciscoLreCpeMIB.setRevisions(
        ("2003-03-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLreCpeMIB.setLastUpdated("200303120000Z")
if mibBuilder.loadTexts:
    ciscoLreCpeMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLreCpeMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: switchsnmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLreCpeMIB.setDescription("The MIB module for the Cisco Long Reach Ethernet Customer Premise Equipment device information. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** CPE - Customer Premise Equipment DSL - Digital Subscriber Loop VDSL - Very High Speed DSL LRE - Long Reach Ethernet ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_ClreCpeMIBNotifications_ObjectIdentity = ObjectIdentity
clreCpeMIBNotifications = _ClreCpeMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 0)
)
_ClreCpeMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
clreCpeMIBNotificationsPrefix = _ClreCpeMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 0, 0)
)
_CiscoLreCpeMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLreCpeMIBObjects = _CiscoLreCpeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1)
)
_ClreCpeDot1dTp_ObjectIdentity = ObjectIdentity
clreCpeDot1dTp = _ClreCpeDot1dTp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 1)
)
_ClreCpeDot1dTpFdbTable_Object = MibTable
clreCpeDot1dTpFdbTable = _ClreCpeDot1dTpFdbTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 1, 1)
)
if mibBuilder.loadTexts:
    clreCpeDot1dTpFdbTable.setStatus("current")
if mibBuilder.loadTexts:
    clreCpeDot1dTpFdbTable.setDescription("A table that supplements the information from the BRIDGE-MIB. The BRIDGE-MIB tracks the MAC address to switch interface mapping in the dot1dTpFdbTable. On the long reach ethernet switch, CPE devices connect to the switch interfaces. Each CPE device has one or more ports. This table maps a MAC address on the switch to an interface associated with a CPE port.")
_ClreCpeDot1dTpFdbEntry_Object = MibTableRow
clreCpeDot1dTpFdbEntry = _ClreCpeDot1dTpFdbEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 1, 1, 1)
)
clreCpeDot1dTpFdbEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dTpFdbAddress"),
)
if mibBuilder.loadTexts:
    clreCpeDot1dTpFdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    clreCpeDot1dTpFdbEntry.setDescription("An entry that supplements the information in the dot1dTpFdbTable table from the BRIDGE-MIB.")
_ClreCpeDot1dBasePortIfIndex_Type = InterfaceIndex
_ClreCpeDot1dBasePortIfIndex_Object = MibTableColumn
clreCpeDot1dBasePortIfIndex = _ClreCpeDot1dBasePortIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 1, 1, 1, 1),
    _ClreCpeDot1dBasePortIfIndex_Type()
)
clreCpeDot1dBasePortIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clreCpeDot1dBasePortIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    clreCpeDot1dBasePortIfIndex.setDescription("The value of the instance of the ifIndex object, define in MIB-II, for the interface corresponding to this CPE port. The Forwarding database on the switch tracks a MAC address and its associated switch interface in the dot1dTpFdbTable table. This object adds information about which port on the CPE the MAC address was learnt on.")
_ClreCpePort_ObjectIdentity = ObjectIdentity
clreCpePort = _ClreCpePort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2)
)
_ClreCpePortTable_Object = MibTable
clreCpePortTable = _ClreCpePortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1)
)
if mibBuilder.loadTexts:
    clreCpePortTable.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortTable.setDescription("A list of LRE CPE port entries. The number of entries is determined by the number of Long Reach Ethernet interfaces (to which the CPE attaches) on the switch and the number of Fast Ethernet ports each CPE supports.")
_ClreCpePortEntry_Object = MibTableRow
clreCpePortEntry = _ClreCpePortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1)
)
clreCpePortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    clreCpePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortEntry.setDescription("Entry containing information for a particular CPE Fast Ethernet port. The entries are created as new CPE devices are discovered. A new CPE device is discovered when the LRE link between that CPE device and the LRE switch becomes operational. These entries are only valid for ifIndexes of ifType ethernetCsmacd(6).")


class _ClreCpePortAdminStatus_Type(Integer32):
    """Custom type clreCpePortAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_ClreCpePortAdminStatus_Type.__name__ = "Integer32"
_ClreCpePortAdminStatus_Object = MibTableColumn
clreCpePortAdminStatus = _ClreCpePortAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1, 1),
    _ClreCpePortAdminStatus_Type()
)
clreCpePortAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clreCpePortAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortAdminStatus.setDescription("The desired state of the CPE port. The testing(3) state indicates that no operational packets can be passed. When a managed system initializes, all CPE ports start with clreCpePortAdminStatus in the down(2) state. As a result of either explicit management action or per configuration information retained by the managed system, clreCpePortAdminStatus is then changed to either the up(1) or testing(3) states (or remains in the down(2) state).")


class _ClreCpePortAdminSpeed_Type(Integer32):
    """Custom type clreCpePortAdminSpeed based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              10000000,
              100000000)
        )
    )
    namedValues = NamedValues(
        *(("autoDetect", 1),
          ("s10000000", 10000000),
          ("s100000000", 100000000))
    )


_ClreCpePortAdminSpeed_Type.__name__ = "Integer32"
_ClreCpePortAdminSpeed_Object = MibTableColumn
clreCpePortAdminSpeed = _ClreCpePortAdminSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1, 2),
    _ClreCpePortAdminSpeed_Type()
)
clreCpePortAdminSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clreCpePortAdminSpeed.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortAdminSpeed.setDescription("This object controls the speed of this CPE Fast Ethernet port. When set to autoDetect(1), the CPE port negotiates with its peer for the optimum speed, either s10000000(10000000) or s100000000(100000000). If the peer does not support the autoDetect(1) capability, the CPE port speed defaults to s10000000(10000000).")


class _ClreCpePortAdminDuplex_Type(Integer32):
    """Custom type clreCpePortAdminDuplex based on Integer32"""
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
        *(("autoDetect", 1),
          ("fullDuplex", 2),
          ("halfDuplex", 3))
    )


_ClreCpePortAdminDuplex_Type.__name__ = "Integer32"
_ClreCpePortAdminDuplex_Object = MibTableColumn
clreCpePortAdminDuplex = _ClreCpePortAdminDuplex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1, 3),
    _ClreCpePortAdminDuplex_Type()
)
clreCpePortAdminDuplex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clreCpePortAdminDuplex.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortAdminDuplex.setDescription("This object controls the duplex of this CPE Fast Ethernet port. When set to autoDetect(1), the CPE port negotiates with its peer for the optimum duplex setting, either fullDuplex(2) or halfDuplex(3). If the peer does not support the autoDetect(1) capability, this CPE port's duplex defaults to halfDuplex(3).")


class _ClreCpePortAdminProtected_Type(TruthValue):
    """Custom type clreCpePortAdminProtected based on TruthValue"""
    defaultValue = 2


_ClreCpePortAdminProtected_Type.__name__ = "TruthValue"
_ClreCpePortAdminProtected_Object = MibTableColumn
clreCpePortAdminProtected = _ClreCpePortAdminProtected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1, 4),
    _ClreCpePortAdminProtected_Type()
)
clreCpePortAdminProtected.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clreCpePortAdminProtected.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortAdminProtected.setDescription("This object configures a CPE Fast Ethernet port as a protected port when its value is set to true. Data traffic is disallowed between two CPE ports configured as protected ports. When the value of this object is set to false, the protected port property of this CPE port is removed. The value of this object can be set to true only on those CPE ports that support the protected port function.Note that the value of this object represents the desired state of the port. The actual state of the port may have a different value.")
_ClreCpePortOperProtected_Type = TruthValue
_ClreCpePortOperProtected_Object = MibTableColumn
clreCpePortOperProtected = _ClreCpePortOperProtected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 1, 2, 1, 1, 5),
    _ClreCpePortOperProtected_Type()
)
clreCpePortOperProtected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clreCpePortOperProtected.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortOperProtected.setDescription("The value represented by this object is the actual protected port state of the CPE port. The object value is true when this CPE port is configured as a protected port. Data packets are not forwarded between two CPE ports configured as protected ports.")
_ClreCpeMIBConformance_ObjectIdentity = ObjectIdentity
clreCpeMIBConformance = _ClreCpeMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2)
)
_ClreCpeMIBCompliances_ObjectIdentity = ObjectIdentity
clreCpeMIBCompliances = _ClreCpeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2, 1)
)
_ClreCpeMIBGroups_ObjectIdentity = ObjectIdentity
clreCpeMIBGroups = _ClreCpeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2, 2)
)

# Managed Objects groups

clreCpeDot1dTpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2, 2, 1)
)
clreCpeDot1dTpGroup.setObjects(
    ("CISCO-LRE-CPE-MIB", "clreCpeDot1dBasePortIfIndex")
)
if mibBuilder.loadTexts:
    clreCpeDot1dTpGroup.setStatus("current")
if mibBuilder.loadTexts:
    clreCpeDot1dTpGroup.setDescription("The collection of MIB objects used to monitor the transparent learning bridge on the LRE CPE.")

clreCpePortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2, 2, 2)
)
clreCpePortGroup.setObjects(
      *(("CISCO-LRE-CPE-MIB", "clreCpePortAdminStatus"),
        ("CISCO-LRE-CPE-MIB", "clreCpePortAdminSpeed"),
        ("CISCO-LRE-CPE-MIB", "clreCpePortAdminDuplex"),
        ("CISCO-LRE-CPE-MIB", "clreCpePortAdminProtected"),
        ("CISCO-LRE-CPE-MIB", "clreCpePortOperProtected"))
)
if mibBuilder.loadTexts:
    clreCpePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    clreCpePortGroup.setDescription("The collection of MIB objects used to manage and monitor LRE CPE Fast Ethernet ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

clreCpeMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 340, 2, 1, 1)
)
clreCpeMIBCompliance.setObjects(
      *(("CISCO-LRE-CPE-MIB", "clreCpePortGroup"),
        ("CISCO-LRE-CPE-MIB", "clreCpeDot1dTpGroup"))
)
if mibBuilder.loadTexts:
    clreCpeMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clreCpeMIBCompliance.setDescription("The compliance statement for switches supporting the LRE CPE devices.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LRE-CPE-MIB",
    **{"ciscoLreCpeMIB": ciscoLreCpeMIB,
       "clreCpeMIBNotifications": clreCpeMIBNotifications,
       "clreCpeMIBNotificationsPrefix": clreCpeMIBNotificationsPrefix,
       "ciscoLreCpeMIBObjects": ciscoLreCpeMIBObjects,
       "clreCpeDot1dTp": clreCpeDot1dTp,
       "clreCpeDot1dTpFdbTable": clreCpeDot1dTpFdbTable,
       "clreCpeDot1dTpFdbEntry": clreCpeDot1dTpFdbEntry,
       "clreCpeDot1dBasePortIfIndex": clreCpeDot1dBasePortIfIndex,
       "clreCpePort": clreCpePort,
       "clreCpePortTable": clreCpePortTable,
       "clreCpePortEntry": clreCpePortEntry,
       "clreCpePortAdminStatus": clreCpePortAdminStatus,
       "clreCpePortAdminSpeed": clreCpePortAdminSpeed,
       "clreCpePortAdminDuplex": clreCpePortAdminDuplex,
       "clreCpePortAdminProtected": clreCpePortAdminProtected,
       "clreCpePortOperProtected": clreCpePortOperProtected,
       "clreCpeMIBConformance": clreCpeMIBConformance,
       "clreCpeMIBCompliances": clreCpeMIBCompliances,
       "clreCpeMIBCompliance": clreCpeMIBCompliance,
       "clreCpeMIBGroups": clreCpeMIBGroups,
       "clreCpeDot1dTpGroup": clreCpeDot1dTpGroup,
       "clreCpePortGroup": clreCpePortGroup}
)
