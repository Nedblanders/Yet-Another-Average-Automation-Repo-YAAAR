# SNMP MIB module (CISCO-BERT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BERT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:01 2026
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

ciscoBertCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 274)
)
if mibBuilder.loadTexts:
    ciscoBertCapability.setRevisions(
        ("2004-08-07 00:00",
         "2003-12-22 00:00",
         "2003-09-19 00:00",
         "2002-10-30 00:00",
         "2002-06-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBertCapability.setLastUpdated("200408070000Z")
if mibBuilder.loadTexts:
    ciscoBertCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBertCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoBertCapability.setDescription("The Agent Capabilities for CISCO-BERT-MIB for Cisco Products Series. - ciscoBertAxsmeCapabilityV3R00 is for Enhanced ATM Switch Service Module(AXSM-E), and Enhanced Processor Switch Module 1(PXM1E) uplink.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoBertAxsmeCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 274, 1)
)
if mibBuilder.loadTexts:
    ciscoBertAxsmeCapabilityV3R00.setProductRelease("MGX8850 Release 3.0")
if mibBuilder.loadTexts:
    ciscoBertAxsmeCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBertAxsmeCapabilityV3R00.setDescription("CISCO-BERT-MIB Capabilities.")

ciscoBertCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 274, 2)
)
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R00.setProductRelease("MGX8850 Release 5.0")
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R00.setDescription("CISCO-BERT-MIB capabilities for Voice Switch Service Module (VXSM) Release 5.0.0")

ciscoBertCapabilityV5R015 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 274, 3)
)
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R015.setProductRelease("MGX8850 Release 5.0.15")
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R015.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBertCapabilityV5R015.setDescription("CISCO-BERT-MIB capabilities for Voice Switch Service Module (VXSM) Release 5.0.15")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BERT-CAPABILITY",
    **{"ciscoBertCapability": ciscoBertCapability,
       "ciscoBertAxsmeCapabilityV3R00": ciscoBertAxsmeCapabilityV3R00,
       "ciscoBertCapabilityV5R00": ciscoBertCapabilityV5R00,
       "ciscoBertCapabilityV5R015": ciscoBertCapabilityV5R015}
)
