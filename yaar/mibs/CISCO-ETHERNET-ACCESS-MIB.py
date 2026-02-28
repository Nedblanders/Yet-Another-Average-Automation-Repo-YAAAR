# SNMP MIB module (CISCO-ETHERNET-ACCESS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ETHERNET-ACCESS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:00 2026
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

(managementDomainIndex,
 vtpVlanIndex) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "managementDomainIndex",
    "vtpVlanIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoEthernetAccessMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466)
)
if mibBuilder.loadTexts:
    ciscoEthernetAccessMIB.setRevisions(
        ("2007-09-14 00:00",
         "2005-01-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEthernetAccessMIB.setLastUpdated("200709140000Z")
if mibBuilder.loadTexts:
    ciscoEthernetAccessMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEthernetAccessMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dsbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoEthernetAccessMIB.setDescription("The tables defined by this MIB module contain a collection of managed objects that are general in nature and apply to an edge device in an organizations network, e.g. a Metro Ethernet network. An edge device, is a customer located equipment, this is the first device which will connect the Service Provider's network and map subscriber traffic into the next layer. The access media could be either CAT5 or fiber. The access device (edge device) can be designed for DSL, Ethernet or other technologies, however, this MIB is designed for Ethernet. Terminology: UNI - User to Network Interface NNI - Network to Network Interface. ENI - Enhanced Network Interface. Enhanced UNI port. module/device - In an environment (specifically, in an SNMP context) consisting of a single chassis which can contain multiple cards, the term 'module' refers to a card and the term 'device' refers to the whole chassis. In an environment where multiple chassis are 'stacked' together, the term 'module' refers to a chassis and the term 'device' refers to the whole stack. In an environment containing only a single chassis without removable cards, the terms 'device' and 'module' both refer to the chassis and its contents.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CeaVlanUNIType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("isolated", 2),
          ("community", 3))
    )

    if mibBuilder.loadTexts:
        description = "The type of a VLAN. 'other' -- this VLAN is not a UNI VLAN 'isolated' -- this VLAN is a UNI isolated VLAN. UNI ports that are members of a UNI isolated VLAN can not communicate with other ports in that VLAN, however NNI ports can communicate with UNI and NNI ports in the same VLAN. 'community' -- this VLAN is a UNI community VLAN. UNI and NNI ports that are members of the community VLAN can communicate with all other UNI and NNI ports in the same VLAN."


# MIB Managed Objects in the order of their OIDs

_CiscoEthernetAccessMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEthernetAccessMIBObjects = _CiscoEthernetAccessMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1)
)
_CeaGlobals_ObjectIdentity = ObjectIdentity
ceaGlobals = _CeaGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 1)
)


class _CeaMaxNNIPorts_Type(Integer32):
    """Custom type ceaMaxNNIPorts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 512),
    )


_CeaMaxNNIPorts_Type.__name__ = "Integer32"
_CeaMaxNNIPorts_Object = MibScalar
ceaMaxNNIPorts = _CeaMaxNNIPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 1, 1),
    _CeaMaxNNIPorts_Type()
)
ceaMaxNNIPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceaMaxNNIPorts.setStatus("current")
if mibBuilder.loadTexts:
    ceaMaxNNIPorts.setDescription("The max number of interfaces per module for which the ceaPortType can have the value 'nni'. The value of 0 is returned by this object if there is no limitation to the number of NNI ports.")


class _CeaMaxUNIVlanCommunityPorts_Type(Integer32):
    """Custom type ceaMaxUNIVlanCommunityPorts based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 512),
    )


_CeaMaxUNIVlanCommunityPorts_Type.__name__ = "Integer32"
_CeaMaxUNIVlanCommunityPorts_Object = MibScalar
ceaMaxUNIVlanCommunityPorts = _CeaMaxUNIVlanCommunityPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 1, 2),
    _CeaMaxUNIVlanCommunityPorts_Type()
)
ceaMaxUNIVlanCommunityPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceaMaxUNIVlanCommunityPorts.setStatus("current")
if mibBuilder.loadTexts:
    ceaMaxUNIVlanCommunityPorts.setDescription("The maximum number of ports on this device for which the ceaUNIVlanType object can have the value 'community'. The value of 0 is returned by this object if there is no limitation to the number of UNI VLAN Communities.")
_CeaConfig_ObjectIdentity = ObjectIdentity
ceaConfig = _CeaConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2)
)
_CeaPortTable_Object = MibTable
ceaPortTable = _CeaPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ceaPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ceaPortTable.setDescription("This table contains Ethernet port specific information. There exists an entry for each Ethernet port with an ifType of 6 (ethernetCsmacd) in this table. Note that the maximum number of NNI ports that can be configured per module on this device is given by the value of ceaMaxNNIPorts.")
_CeaPortEntry_Object = MibTableRow
ceaPortEntry = _CeaPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 1, 1)
)
ceaPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ceaPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceaPortEntry.setDescription("A set of Ethernet port specific parameters for a device which can be configured with a mixture of port types defined by the ceaPortType object.")


class _CeaPortType_Type(Integer32):
    """Custom type ceaPortType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 1),
          ("uni", 2),
          ("nni", 3),
          ("eni", 4))
    )


_CeaPortType_Type.__name__ = "Integer32"
_CeaPortType_Object = MibTableColumn
ceaPortType = _CeaPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 1, 1, 1),
    _CeaPortType_Type()
)
ceaPortType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceaPortType.setStatus("current")
if mibBuilder.loadTexts:
    ceaPortType.setDescription("The current configuration of the port. Only ports that are supported by the ceaPortCapability object can be set. Unspecified port type is any other port type than NNI, UNI or ENI. unspecified = Not UNI, or NNI, or ENI uni = User to Network Interface port type. nni = Network to Network Interface port type. eni = Enhanced UNI port type.")


class _CeaPortCapability_Type(Bits):
    """Custom type ceaPortCapability based on Bits"""
    namedValues = NamedValues(
        *(("nni", 0),
          ("uni", 1),
          ("eni", 2))
    )

_CeaPortCapability_Type.__name__ = "Bits"
_CeaPortCapability_Object = MibTableColumn
ceaPortCapability = _CeaPortCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 1, 1, 2),
    _CeaPortCapability_Type()
)
ceaPortCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceaPortCapability.setStatus("current")
if mibBuilder.loadTexts:
    ceaPortCapability.setDescription("Types supported by the Ethernet port. If a port doesn't support the port type the ceaPortType will not allow set of the unsupported type. nni = Port supports NNI. uni = Port supports UNI. eni = Port supports ENI.")
_CeaUNIVlanTable_Object = MibTable
ceaUNIVlanTable = _CeaUNIVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ceaUNIVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    ceaUNIVlanTable.setDescription("This table contains UNI VLAN information for all the VLANs which currently exist on this device. The number of UNI ports that can belong to a VLAN type 'community' is limited by the ceaMaxUNIVlanCommunityPorts object.")
_CeaUNIVlanEntry_Object = MibTableRow
ceaUNIVlanEntry = _CeaUNIVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 2, 1)
)
ceaUNIVlanEntry.setIndexNames(
    (0, "CISCO-VTP-MIB", "managementDomainIndex"),
    (0, "CISCO-VTP-MIB", "vtpVlanIndex"),
)
if mibBuilder.loadTexts:
    ceaUNIVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceaUNIVlanEntry.setDescription("There is an entry in this table for each VLAN that exist on this device.")
_CeaUNIVlanType_Type = CeaVlanUNIType
_CeaUNIVlanType_Object = MibTableColumn
ceaUNIVlanType = _CeaUNIVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 1, 2, 2, 1, 1),
    _CeaUNIVlanType_Type()
)
ceaUNIVlanType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceaUNIVlanType.setStatus("current")
if mibBuilder.loadTexts:
    ceaUNIVlanType.setDescription("Indicates the VLAN type defined for the UNI VLAN.")
_CiscoEthernetAccessMIBConform_ObjectIdentity = ObjectIdentity
ciscoEthernetAccessMIBConform = _CiscoEthernetAccessMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2)
)
_CEthernetAccessMIBCompliances_ObjectIdentity = ObjectIdentity
cEthernetAccessMIBCompliances = _CEthernetAccessMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2, 1)
)
_CEthernetAccessMIBGroups_ObjectIdentity = ObjectIdentity
cEthernetAccessMIBGroups = _CEthernetAccessMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2, 2)
)

# Managed Objects groups

ceaPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2, 2, 1)
)
ceaPortGroup.setObjects(
      *(("CISCO-ETHERNET-ACCESS-MIB", "ceaMaxNNIPorts"),
        ("CISCO-ETHERNET-ACCESS-MIB", "ceaPortType"),
        ("CISCO-ETHERNET-ACCESS-MIB", "ceaPortCapability"))
)
if mibBuilder.loadTexts:
    ceaPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceaPortGroup.setDescription("A collection of managed objects defining port types.")

ceaVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2, 2, 2)
)
ceaVlanGroup.setObjects(
      *(("CISCO-ETHERNET-ACCESS-MIB", "ceaMaxUNIVlanCommunityPorts"),
        ("CISCO-ETHERNET-ACCESS-MIB", "ceaUNIVlanType"))
)
if mibBuilder.loadTexts:
    ceaVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceaVlanGroup.setDescription("A collection of managed objects defining VLAN types.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cEthernetAccessMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 466, 2, 1, 1)
)
cEthernetAccessMIBCompliance.setObjects(
      *(("CISCO-ETHERNET-ACCESS-MIB", "ceaPortGroup"),
        ("CISCO-ETHERNET-ACCESS-MIB", "ceaVlanGroup"))
)
if mibBuilder.loadTexts:
    cEthernetAccessMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cEthernetAccessMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-ETHERNET-ACCESS-MIB. Implementation of this MIB is mandatory for any platform that have Ethernet UNI/NNI capable interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ETHERNET-ACCESS-MIB",
    **{"CeaVlanUNIType": CeaVlanUNIType,
       "ciscoEthernetAccessMIB": ciscoEthernetAccessMIB,
       "ciscoEthernetAccessMIBObjects": ciscoEthernetAccessMIBObjects,
       "ceaGlobals": ceaGlobals,
       "ceaMaxNNIPorts": ceaMaxNNIPorts,
       "ceaMaxUNIVlanCommunityPorts": ceaMaxUNIVlanCommunityPorts,
       "ceaConfig": ceaConfig,
       "ceaPortTable": ceaPortTable,
       "ceaPortEntry": ceaPortEntry,
       "ceaPortType": ceaPortType,
       "ceaPortCapability": ceaPortCapability,
       "ceaUNIVlanTable": ceaUNIVlanTable,
       "ceaUNIVlanEntry": ceaUNIVlanEntry,
       "ceaUNIVlanType": ceaUNIVlanType,
       "ciscoEthernetAccessMIBConform": ciscoEthernetAccessMIBConform,
       "cEthernetAccessMIBCompliances": cEthernetAccessMIBCompliances,
       "cEthernetAccessMIBCompliance": cEthernetAccessMIBCompliance,
       "cEthernetAccessMIBGroups": cEthernetAccessMIBGroups,
       "ceaPortGroup": ceaPortGroup,
       "ceaVlanGroup": ceaVlanGroup}
)
