# SNMP MIB module (CISCO-DOT11-ANTENNA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-ANTENNA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:39 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDot11AntennaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384)
)
if mibBuilder.loadTexts:
    ciscoDot11AntennaMIB.setRevisions(
        ("2016-02-15 00:00",
         "2003-12-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoDot11AntennaMIB.setLastUpdated("201602150000Z")
if mibBuilder.loadTexts:
    ciscoDot11AntennaMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoDot11AntennaMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11AntennaMIB.setDescription("This MIB is intended to be implemented on 802.11 Access Points and Wireless Bridges to provide information about the antennas connected to their 802.11 interfaces. The NMS retrieves the configured antenna parameters and uses it to calculate the recommended radio settings to be applied to the Access Points being managed to achieve optimum coverage and throughput. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. Wireless Bridge An 802.11 entity that provides wireless connectivity between two wired LAN segments and is used in point- to-point or point-multipoint configurations. Repeater-AP A repeater is a 'wireless AP' that is attached to a parent AP on an 802.11 primary port. The Ethernet port is disabled in a Repeater-AP. Antenna A passive device connected to the 802.11 interface that is used for transmission and reception of the radio signals. Antennas transmit radio signals in all directions (omnidirectional) or in a particular direction(directional, high-gain). Antenna Gain The Antenna Gain is the measure of the amount of amplification done on the input radio signal by the antenna. Amplification is done by virtue of focussing the RF radiation into a tighter beam. Antenna Gain is expressed as dBi units. Attenuator An attenuator circuit allows a known source of power to be reduced by a predetermined factor usually expressed as decibels. This power reduction is achieved by the attenuator without introducing distortion. An attenuator may be used in either audio or radio signal circuits. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CDot11AntennaMIBObjects_ObjectIdentity = ObjectIdentity
cDot11AntennaMIBObjects = _CDot11AntennaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1)
)
_CDot11AntennaGlobal_ObjectIdentity = ObjectIdentity
cDot11AntennaGlobal = _CDot11AntennaGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1, 1)
)
_CDot11AntennaTable_Object = MibTable
cDot11AntennaTable = _CDot11AntennaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cDot11AntennaTable.setStatus("current")
if mibBuilder.loadTexts:
    cDot11AntennaTable.setDescription("This table holds the specification of the antenna connected to the 802.11 interfaces of an infrastructure device like an AP or Bridge. The table gets populated when the administrator configures the 802.11 interface with information about the antenna connected to it. This table has a sparse dependent relationship with ifTable defined in IF-MIB. There exists an entry in this table corresponding to the entry for each dot11 interface found in ifTable. This table is not applicable to virtual dot11 interfaces. ")
_CDot11AntennaEntry_Object = MibTableRow
cDot11AntennaEntry = _CDot11AntennaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1, 1, 1, 1)
)
cDot11AntennaEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cDot11AntennaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cDot11AntennaEntry.setDescription("An entry corresponds to the set of operational parameters of the antenna connected to the 802.11 interface identified by ifIndex. ")
_CDot11AntennaIsGainConfigured_Type = TruthValue
_CDot11AntennaIsGainConfigured_Object = MibTableColumn
cDot11AntennaIsGainConfigured = _CDot11AntennaIsGainConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1, 1, 1, 1, 1),
    _CDot11AntennaIsGainConfigured_Type()
)
cDot11AntennaIsGainConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11AntennaIsGainConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cDot11AntennaIsGainConfigured.setDescription("This flag indicates whether the 802.11 interface is connected to an external antenna and/or the attenuator and configured with the resultant gain or not. If the interface has an external antenna and/or an attenuator connected to it and has been configured with the resultant gain, the value of this object is 'true'. This object, when 'false', indicates that both the external antenna and the attenuator are physically disconnected from the 802.11 interface. Also, the query to the object cDot11AntennaResultantGain returns the default gain corresponding to the PHY type of that 802.11 interface when this object's value is 'false'. ")


class _CDot11AntennaResultantGain_Type(Integer32):
    """Custom type cDot11AntennaResultantGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-128, 128),
    )


_CDot11AntennaResultantGain_Type.__name__ = "Integer32"
_CDot11AntennaResultantGain_Object = MibTableColumn
cDot11AntennaResultantGain = _CDot11AntennaResultantGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 1, 1, 1, 1, 2),
    _CDot11AntennaResultantGain_Type()
)
cDot11AntennaResultantGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cDot11AntennaResultantGain.setStatus("current")
if mibBuilder.loadTexts:
    cDot11AntennaResultantGain.setDescription("This object, expressed in dB, is used to calculate the appropriate radio settings for the wireless infrastructure devices being managed. The semantics are as follows. For a dot11 interface without an external antenna and an attenuator connected to it, the value of this object is the default gain corresponding to the PHY type of that respective interface. If the particular dot11 interface is connected to an external antenna in the presence of an attenuator, this object holds the value that is the resultant of the gain of the antenna as specified by the antenna's hardware specification and the attenuation introduced by the attenuator, as configured by the administrator. In the absence of an attenuator, the value held by this object is the exact value of the gain of the external antenna configured by the administrator as specified by the antenna's hardware specification, if an external antenna is connected to the 802.11 interface. In the absence of an external antenna, if the attenuator is present, the value of this object is is the amount of attenuation that is intended to be introduced to control the output power, as configured by the administrator. The value of this object is reverted back by the agent to the default gain corresponding to the PHY type of the particular 802.11 interface, when both the external antenna and the attenuator are physically disconnected from the particular interface and the gain configured earlier is cleared by the administrator. ")
_CDot11AntennaMIBConform_ObjectIdentity = ObjectIdentity
cDot11AntennaMIBConform = _CDot11AntennaMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 2)
)
_CDot11AntennaMIBCompliances_ObjectIdentity = ObjectIdentity
cDot11AntennaMIBCompliances = _CDot11AntennaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 2, 1)
)
_CDot11AntennaMIBGroups_ObjectIdentity = ObjectIdentity
cDot11AntennaMIBGroups = _CDot11AntennaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 2, 2)
)

# Managed Objects groups

cDot11AntennaGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 2, 2, 1)
)
cDot11AntennaGlobalGroup.setObjects(
      *(("CISCO-DOT11-ANTENNA-MIB", "cDot11AntennaIsGainConfigured"),
        ("CISCO-DOT11-ANTENNA-MIB", "cDot11AntennaResultantGain"))
)
if mibBuilder.loadTexts:
    cDot11AntennaGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cDot11AntennaGlobalGroup.setDescription("This collection of objects provide information about the antenna connected to the 802.11 interfaces of a WLAN infrastructure device like an Access Point or a Bridge. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cDot11AntennaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 384, 2, 1, 1)
)
cDot11AntennaMIBCompliance.setObjects(
    ("CISCO-DOT11-ANTENNA-MIB", "cDot11AntennaGlobalGroup")
)
if mibBuilder.loadTexts:
    cDot11AntennaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cDot11AntennaMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoDot11AntennaMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-ANTENNA-MIB",
    **{"ciscoDot11AntennaMIB": ciscoDot11AntennaMIB,
       "cDot11AntennaMIBObjects": cDot11AntennaMIBObjects,
       "cDot11AntennaGlobal": cDot11AntennaGlobal,
       "cDot11AntennaTable": cDot11AntennaTable,
       "cDot11AntennaEntry": cDot11AntennaEntry,
       "cDot11AntennaIsGainConfigured": cDot11AntennaIsGainConfigured,
       "cDot11AntennaResultantGain": cDot11AntennaResultantGain,
       "cDot11AntennaMIBConform": cDot11AntennaMIBConform,
       "cDot11AntennaMIBCompliances": cDot11AntennaMIBCompliances,
       "cDot11AntennaMIBCompliance": cDot11AntennaMIBCompliance,
       "cDot11AntennaMIBGroups": cDot11AntennaMIBGroups,
       "cDot11AntennaGlobalGroup": cDot11AntennaGlobalGroup}
)
