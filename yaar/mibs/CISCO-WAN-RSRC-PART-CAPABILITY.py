# SNMP MIB module (CISCO-WAN-RSRC-PART-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-RSRC-PART-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:23 2026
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

ciscoWanRsrcPartCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 260)
)
if mibBuilder.loadTexts:
    ciscoWanRsrcPartCapability.setRevisions(
        ("2005-04-26 00:00",
         "2004-09-29 00:00",
         "2003-11-13 00:00",
         "2002-11-11 00:00",
         "2002-03-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanRsrcPartCapability.setLastUpdated("200504260000Z")
if mibBuilder.loadTexts:
    ciscoWanRsrcPartCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanRsrcPartCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanRsrcPartCapability.setDescription("The Agent Capabilities for CISCO-WAN-RSRC-PART-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cwRsrcPartCapabilityV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 1)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV2R00.setProductRelease("""\
MGX8850 Release 2.0.00
                          and Release 2.1.00""")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV2R00.setDescription("CISCO-WAN-RSRC-PART-MIB Capabilities for ATM Switch Service Module(AXSM).")

cwRsrcPartCapabilityRpmV2R0160 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 2)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmV2R0160.setProductRelease("MGX8850 Release 2.1.60")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmV2R0160.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmV2R0160.setDescription("Agent Capabilities for CISCO-WAN-RSRC-PART-MIB for RPM-PR Module.")

cwRsrcPartCapabilityRpmxfV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 3)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmxfV12R02.setProductRelease("""\
IOS Release 12.2.
                          MGX8850 Release 3.0.00.""")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmxfV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityRpmxfV12R02.setDescription("Agent Capabilities for CISCO-WAN-RSRC-PART-MIB for RPM-XF Module.")

cwRsrcPartCapabilityV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 4)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV4R00.setProductRelease("MGX8850 Release 4.0.00")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV4R00.setDescription("CISCO-WAN-RSRC-PART-MIB Capabilities for ATM Switch Service Module(AXSM), AXSM-XG and PXM1E")

cwRsrcPartCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 5)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV5R00.setProductRelease("MGX8850 Release 5.0.0")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityV5R00.setDescription("Agent capabilities for VXSM module in Release 5.0.0.")

cwRsrcPartCapabilityAxsmeV2R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 6)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV2R00.setProductRelease("""\
MGX8850 Release 2.0.00
                          and Release 2.1.00""")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV2R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV2R00.setDescription("CISCO-WAN-RSRC-PART-MIB Capabilities for Enhanced AXSM(AXSM-E).")

cwRsrcPartCapabilityAxsmeV4R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 7)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV4R00.setProductRelease("MGX8850 Release 4.0.00")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV4R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV4R00.setDescription("CISCO-WAN-RSRC-PART-MIB Capabilities for Enhanced AXSM(AXSM-E)")

cwRsrcPartCapabilityAxsmeV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 260, 8)
)
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV5R00.setProductRelease("MGX8850 Release 5.0.00")
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwRsrcPartCapabilityAxsmeV5R00.setDescription("CISCO-WAN-RSRC-PART-MIB Capabilities for Enhanced AXSM(AXSM-E).")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-RSRC-PART-CAPABILITY",
    **{"ciscoWanRsrcPartCapability": ciscoWanRsrcPartCapability,
       "cwRsrcPartCapabilityV2R00": cwRsrcPartCapabilityV2R00,
       "cwRsrcPartCapabilityRpmV2R0160": cwRsrcPartCapabilityRpmV2R0160,
       "cwRsrcPartCapabilityRpmxfV12R02": cwRsrcPartCapabilityRpmxfV12R02,
       "cwRsrcPartCapabilityV4R00": cwRsrcPartCapabilityV4R00,
       "cwRsrcPartCapabilityV5R00": cwRsrcPartCapabilityV5R00,
       "cwRsrcPartCapabilityAxsmeV2R00": cwRsrcPartCapabilityAxsmeV2R00,
       "cwRsrcPartCapabilityAxsmeV4R00": cwRsrcPartCapabilityAxsmeV4R00,
       "cwRsrcPartCapabilityAxsmeV5R00": cwRsrcPartCapabilityAxsmeV5R00}
)
