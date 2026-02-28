# SNMP MIB module (CISCO-IETF-PW-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PW-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:52 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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

cpwTCMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 20000, 1)
)
if mibBuilder.loadTexts:
    cpwTCMIB.setRevisions(
        ("2006-07-21 12:00",
         "2003-02-26 12:00",
         "2002-05-28 12:00",
         "2002-01-30 12:00",
         "2001-12-20 12:00",
         "2001-07-12 12:00")
    )
if mibBuilder.loadTexts:
    cpwTCMIB.setLastUpdated("200607211200Z")
if mibBuilder.loadTexts:
    cpwTCMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cpwTCMIB.setContactInfo(" Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01824 Tel: +1-978-497-3051 Email: tnadeau@cisco.com MPLS MIB Development Team Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01924 Tel: +1-978-497-3989 Email: ch-mpls-mib-dev@cisco.com ")
if mibBuilder.loadTexts:
    cpwTCMIB.setDescription("This MIB Module provides Textual Conventions and OBJECT-IDENTITY Objects to be used PW services.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CpwGroupID(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An administrative identification mechanism for grouping a set of service-specific pseudo-wire services. May only have local significance."


class CpwVcIDType(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Virtual Circuit Identifier. Used to identify the VC (together with some other fields) in the signaling session. Zero if the VC is set-up manually."


class CpwVcIndexType(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Virtual Circuit Index. Locally unique index for indexing several MIB tables associated with a particular VC."


class CpwVcVlanCfg(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4097),
    )

    if mibBuilder.loadTexts:
        description = "VLAN configuration for Ethernet PW. Values between 0 to 4095 indicate the actual VLAN field value. A value of 4096 indicates that the object refer to untagged frames, i.e. frames without 802.1Q field. A value of 4097 indicates that the object is not relevant."


class CpwOperStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("dormant", 5),
          ("notPresent", 6),
          ("lowerLayerDown", 7))
    )

    if mibBuilder.loadTexts:
        description = "Indicate the operational status of the PW VC. - up: Ready to pass packets. - down: If PW signaling has not yet finished, or indications available at the service level indicate that the VC is not passing packets. - testing: If AdminStatus at the VC level is set to test. - dormant: The VC is not available because of the required resources are occupied VC with higher priority VCs . - notPresent: Some component is missing to accomplish the set up of the VC. - lowerLayerDown: The underlying PSN or outer tunnel is not in OperStatus 'up'. "


class CpwVcType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19)
        )
    )
    namedValues = NamedValues(
        *(("other", 0),
          ("frameRelay", 1),
          ("atmAal5Vcc", 2),
          ("atmTransparent", 3),
          ("ethernetVLAN", 4),
          ("ethernet", 5),
          ("hdlc", 6),
          ("ppp", 7),
          ("cep", 8),
          ("atmVccCell", 9),
          ("atmVpcCell", 10),
          ("ethernetVPLS", 11),
          ("e1Satop", 12),
          ("t1Satop", 13),
          ("e3Satop", 14),
          ("t3Satop", 15),
          ("basicCesPsn", 16),
          ("basicTdmIp", 17),
          ("tdmCasCesPsn", 18),
          ("tdmCasTdmIp", 19))
    )

    if mibBuilder.loadTexts:
        description = "Indicate the VC type (i.e. the carried service). Note: the exact set of VC types is yet to be worked out by the WG. "


# MIB Managed Objects in the order of their OIDs

_CpwMIB_ObjectIdentity = ObjectIdentity
cpwMIB = _CpwMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 20000)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PW-TC-MIB",
    **{"CpwGroupID": CpwGroupID,
       "CpwVcIDType": CpwVcIDType,
       "CpwVcIndexType": CpwVcIndexType,
       "CpwVcVlanCfg": CpwVcVlanCfg,
       "CpwOperStatus": CpwOperStatus,
       "CpwVcType": CpwVcType,
       "cpwMIB": cpwMIB,
       "cpwTCMIB": cpwTCMIB}
)
