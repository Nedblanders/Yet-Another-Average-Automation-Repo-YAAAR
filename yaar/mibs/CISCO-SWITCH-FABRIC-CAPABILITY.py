# SNMP MIB module (CISCO-SWITCH-FABRIC-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-FABRIC-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:53 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSwitchFabricCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 618)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapability.setRevisions(
        ("2014-09-16 00:00",
         "2013-07-17 00:00",
         "2013-07-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapability.setLastUpdated("201409160000Z")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapability.setDescription("The capabilities description of CISCO-SWITCH-FABRIC-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSwitchFabricCapNxOSV06R0104PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 618, 1)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0104PN7k.setProductRelease("Cisco NX-OS 6.1(4) on Nexus 7000 series devices.")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0104PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0104PN7k.setDescription("CISCO-SWITCH-FABRIC-MIB capabilities.")

ciscoSwitchFabricCapNxOSV06R0201PMds = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 618, 2)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0201PMds.setProductRelease("Cisco NX-OS 6.2(1) on MDS series devices.")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0201PMds.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0201PMds.setDescription("CISCO-SWITCH-FABRIC-MIB capabilities.")

ciscoSwitchFabricCapV15R0102SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 618, 3)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapV15R0102SYPCat6K.setProductRelease("""\
Cisco IOS 15.1(2)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapV15R0102SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapV15R0102SYPCat6K.setDescription("CISCO-SWITCH-FABRIC-MIB capabilities.")

ciscoSwitchFabricCapNxOSV06R0210PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 618, 4)
)
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0210PN7k.setProductRelease("Cisco NX-OS 6.2(10) on Nexus 7000 series devices.")
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0210PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSwitchFabricCapNxOSV06R0210PN7k.setDescription("CISCO-SWITCH-FABRIC-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-FABRIC-CAPABILITY",
    **{"ciscoSwitchFabricCapability": ciscoSwitchFabricCapability,
       "ciscoSwitchFabricCapNxOSV06R0104PN7k": ciscoSwitchFabricCapNxOSV06R0104PN7k,
       "ciscoSwitchFabricCapNxOSV06R0201PMds": ciscoSwitchFabricCapNxOSV06R0201PMds,
       "ciscoSwitchFabricCapV15R0102SYPCat6K": ciscoSwitchFabricCapV15R0102SYPCat6K,
       "ciscoSwitchFabricCapNxOSV06R0210PN7k": ciscoSwitchFabricCapNxOSV06R0210PN7k}
)
