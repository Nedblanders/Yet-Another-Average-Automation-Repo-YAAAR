# SNMP MIB module (CISCO-WAN-ATM-CONN-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-CONN-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:05 2026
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

ciscoWanAtmConnCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 380)
)
if mibBuilder.loadTexts:
    ciscoWanAtmConnCapability.setRevisions(
        ("2004-02-07 00:00",
         "2002-03-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanAtmConnCapability.setLastUpdated("200402070000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmConnCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmConnCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAtmConnCapability.setDescription("The agent capabilities for CISCO-WAN-ATM-CONN-MIB in MGX8800 Series. - The capability cwAtmConnCapabilityAxsmV2R0160 is for AXSM in MGX Release 2.1.60. - The capability cwAtmConnCapabilityAxsmeV2R0160 is for AXSM-E in MGX Release 2.1.60. - The capability cwAtmConnCapabilityRpmprV2R0160 is for RPM-PR in MGX Release 2.1.60. - The capability cwAtmConnCapabilityBpxsesV3R00 is for AXSM in MGX Release 3.0.00. - The capability cwAtmConnCapabilityAxsmV3R00 is for AXSM in MGX Release 3.0.00. - The capability cwAtmConnCapabilityAxsmeV3R00 is for AXSM-E in MGX Release 3.0.00. - The capability cwAtmConnCapabilityPxm1eV3R00 is for AXSM-E in MGX Release 3.0.00. - The capability cwAtmConnCapabilityRpmprV3R00 is for RPM-PR in MGX Release 3.0.00. - The capability cwAtmConnCapabilityRpmxfV12R02 is for RPM-XF in MGX Release 3.0.00. - The capability cwAtmConnCapabilityV5R00 is for MPSM155 & VXSM in MGX Release 5.0.00.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cwAtmConnCapabilityAxsmV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 1)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV2R0160.setProductRelease("MGX8850 Release 2.1.60.")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV2R0160.setDescription("Agent capabilities for ATM Switch Service Module(AXSM).")

cwAtmConnCapabilityAxsmeV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 2)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV2R0160.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV2R0160.setDescription("Agent capabilities for Enhanced AXSM(AXSM-E).")

cwAtmConnCapabilityRpmprV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 3)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV2R0160.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV2R0160.setDescription("Agent capabilities for RPM-PR module.")

cwAtmConnCapabilityBpxsesV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 4)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityBpxsesV3R00.setProductRelease("BPX SES Release 3.0.00")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityBpxsesV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityBpxsesV3R00.setDescription("Agent capabilities for BPX SES.")

cwAtmConnCapabilityAxsmV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 5)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV3R00.setProductRelease("MGX8850 Release 3.0.00.")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmV3R00.setDescription("Agent capabilities for AXSM module.")

cwAtmConnCapabilityAxsmeV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 6)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV3R00.setProductRelease("MGX8850 Release 3.0.00.")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityAxsmeV3R00.setDescription("Agent capabilities for AXSM-E module.")

cwAtmConnCapabilityPxm1eV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 7)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityPxm1eV3R00.setProductRelease("MGX8850 Release 3.0.00.")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityPxm1eV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityPxm1eV3R00.setDescription("Agent capabilities for PXM1-E module.")

cwAtmConnCapabilityRpmprV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 8)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV3R00.setProductRelease("MGX8850 Release 3.0.00")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmprV3R00.setDescription("Agent capabilities for RPM-PR module.")

cwAtmConnCapabilityRpmxfV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 9)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmxfV12R02.setProductRelease("""\
IOS Release 12.2
                          in MGX8850 Release 3.0.00""")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmxfV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityRpmxfV12R02.setDescription("Agent capabilities for RPM-XF module.")

cwAtmConnCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 380, 10)
)
if mibBuilder.loadTexts:
    cwAtmConnCapabilityV5R00.setProductRelease("MGX8850 Release 5.0.00.")
if mibBuilder.loadTexts:
    cwAtmConnCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwAtmConnCapabilityV5R00.setDescription("Agent capabilities for MPSM155 and Voice Switch Service Module - VXSM")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-CONN-CAPABILITY",
    **{"ciscoWanAtmConnCapability": ciscoWanAtmConnCapability,
       "cwAtmConnCapabilityAxsmV2R0160": cwAtmConnCapabilityAxsmV2R0160,
       "cwAtmConnCapabilityAxsmeV2R0160": cwAtmConnCapabilityAxsmeV2R0160,
       "cwAtmConnCapabilityRpmprV2R0160": cwAtmConnCapabilityRpmprV2R0160,
       "cwAtmConnCapabilityBpxsesV3R00": cwAtmConnCapabilityBpxsesV3R00,
       "cwAtmConnCapabilityAxsmV3R00": cwAtmConnCapabilityAxsmV3R00,
       "cwAtmConnCapabilityAxsmeV3R00": cwAtmConnCapabilityAxsmeV3R00,
       "cwAtmConnCapabilityPxm1eV3R00": cwAtmConnCapabilityPxm1eV3R00,
       "cwAtmConnCapabilityRpmprV3R00": cwAtmConnCapabilityRpmprV3R00,
       "cwAtmConnCapabilityRpmxfV12R02": cwAtmConnCapabilityRpmxfV12R02,
       "cwAtmConnCapabilityV5R00": cwAtmConnCapabilityV5R00}
)
