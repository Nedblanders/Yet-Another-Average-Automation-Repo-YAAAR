# SNMP MIB module (CISCO-SMI) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SMI.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:12 2026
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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cisco = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9)
)
if mibBuilder.loadTexts:
    cisco.setRevisions(
        ("2016-01-15 00:00",
         "2012-08-29 00:00",
         "2009-02-03 00:00",
         "2002-03-21 00:00",
         "2001-05-22 00:00",
         "2000-11-01 22:46",
         "2000-01-11 00:00",
         "1997-04-09 00:00",
         "1995-05-16 00:00",
         "1994-04-26 20:00")
    )
if mibBuilder.loadTexts:
    cisco.setLastUpdated("201601150000Z")
if mibBuilder.loadTexts:
    cisco.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cisco.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    cisco.setDescription("The Structure of Management Information for the Cisco enterprise.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoProducts_ObjectIdentity = ObjectIdentity
ciscoProducts = _CiscoProducts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 1)
)
if mibBuilder.loadTexts:
    ciscoProducts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoProducts.setDescription("ciscoProducts is the root OBJECT IDENTIFIER from which sysObjectID values are assigned. Actual values are defined in CISCO-PRODUCTS-MIB.")
_Local_ObjectIdentity = ObjectIdentity
local = _Local_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 2)
)
if mibBuilder.loadTexts:
    local.setStatus("current")
if mibBuilder.loadTexts:
    local.setDescription("Subtree beneath which pre-10.2 MIBS were built.")
_Temporary_ObjectIdentity = ObjectIdentity
temporary = _Temporary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 3)
)
if mibBuilder.loadTexts:
    temporary.setStatus("current")
if mibBuilder.loadTexts:
    temporary.setDescription("Subtree beneath which pre-10.2 experiments were placed.")
_Pakmon_ObjectIdentity = ObjectIdentity
pakmon = _Pakmon_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 4)
)
if mibBuilder.loadTexts:
    pakmon.setStatus("current")
if mibBuilder.loadTexts:
    pakmon.setDescription("reserved for pakmon")
_Workgroup_ObjectIdentity = ObjectIdentity
workgroup = _Workgroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 5)
)
if mibBuilder.loadTexts:
    workgroup.setStatus("current")
if mibBuilder.loadTexts:
    workgroup.setDescription("subtree reserved for use by the Workgroup Business Unit")
_OtherEnterprises_ObjectIdentity = ObjectIdentity
otherEnterprises = _OtherEnterprises_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 6)
)
if mibBuilder.loadTexts:
    otherEnterprises.setStatus("current")
if mibBuilder.loadTexts:
    otherEnterprises.setDescription("otherEnterprises provides a root object identifier from which mibs produced by other companies may be placed. mibs produced by other enterprises are typicially implemented with the object identifiers as defined in the mib, but if the mib is deemed to be uncontrolled, we may reroot the mib at this subtree in order to have a controlled version.")
_CiscoSB_ObjectIdentity = ObjectIdentity
ciscoSB = _CiscoSB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 6, 1)
)
if mibBuilder.loadTexts:
    ciscoSB.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSB.setDescription("ciscoSB provides root Object Identifier for Management Information Base for products of Cisco Small Business. This includes products rebranded from linksys aquisition. MIB numbers under this root are managed and controlled by ciscosb_mib@cisco.com.")
_CiscoSMB_ObjectIdentity = ObjectIdentity
ciscoSMB = _CiscoSMB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 6, 2)
)
if mibBuilder.loadTexts:
    ciscoSMB.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSMB.setDescription("ciscoSMB provides root Object Identifier for Management Information Base for products of Cisco built for Small and Medium Business market.The MIB numbers under this root are managed and controlled by ciscosmb_mib@cisco.com")
_CiscoAgentCapability_ObjectIdentity = ObjectIdentity
ciscoAgentCapability = _CiscoAgentCapability_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7)
)
if mibBuilder.loadTexts:
    ciscoAgentCapability.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAgentCapability.setDescription("ciscoAgentCapability provides a root object identifier from which AGENT-CAPABILITIES values may be assigned.")
_CiscoConfig_ObjectIdentity = ObjectIdentity
ciscoConfig = _CiscoConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 8)
)
if mibBuilder.loadTexts:
    ciscoConfig.setStatus("current")
if mibBuilder.loadTexts:
    ciscoConfig.setDescription("ciscoConfig is the main subtree for configuration mibs.")
_CiscoMgmt_ObjectIdentity = ObjectIdentity
ciscoMgmt = _CiscoMgmt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9)
)
if mibBuilder.loadTexts:
    ciscoMgmt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoMgmt.setDescription("ciscoMgmt is the main subtree for new mib development.")
_CiscoExperiment_ObjectIdentity = ObjectIdentity
ciscoExperiment = _CiscoExperiment_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10)
)
if mibBuilder.loadTexts:
    ciscoExperiment.setStatus("current")
if mibBuilder.loadTexts:
    ciscoExperiment.setDescription("ciscoExperiment provides a root object identifier from which experimental mibs may be temporarily based. mibs are typicially based here if they fall in one of two categories 1) are IETF work-in-process mibs which have not been assigned a permanent object identifier by the IANA. 2) are cisco work-in-process which has not been assigned a permanent object identifier by the cisco assigned number authority, typicially because the mib is not ready for deployment. NOTE WELL: support for mibs in the ciscoExperiment subtree will be deleted when a permanent object identifier assignment is made.")
_CiscoAdmin_ObjectIdentity = ObjectIdentity
ciscoAdmin = _CiscoAdmin_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11)
)
if mibBuilder.loadTexts:
    ciscoAdmin.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAdmin.setDescription("ciscoAdmin is reserved for administratively assigned OBJECT IDENTIFIERS, i.e. those not associated with MIB objects")
_CiscoProxy_ObjectIdentity = ObjectIdentity
ciscoProxy = _CiscoProxy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 1)
)
if mibBuilder.loadTexts:
    ciscoProxy.setStatus("current")
if mibBuilder.loadTexts:
    ciscoProxy.setDescription("ciscoProxy OBJECT IDENTIFIERS are used to uniquely name party mib records created to proxy for SNMPv1.")
_CiscoPartyProxy_ObjectIdentity = ObjectIdentity
ciscoPartyProxy = _CiscoPartyProxy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 1, 1)
)
_CiscoContextProxy_ObjectIdentity = ObjectIdentity
ciscoContextProxy = _CiscoContextProxy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 1, 2)
)
_CiscoRptrGroupObjectID_ObjectIdentity = ObjectIdentity
ciscoRptrGroupObjectID = _CiscoRptrGroupObjectID_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2)
)
if mibBuilder.loadTexts:
    ciscoRptrGroupObjectID.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRptrGroupObjectID.setDescription("ciscoRptrGroupObjectID OBJECT IDENTIFIERS are used to uniquely identify groups of repeater ports for use by the SNMP-REPEATER-MIB (RFC 1516) rptrGroupObjectID object.")
_CiscoUnknownRptrGroup_ObjectIdentity = ObjectIdentity
ciscoUnknownRptrGroup = _CiscoUnknownRptrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoUnknownRptrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnknownRptrGroup.setDescription("The identity of an unknown repeater port group.")
_Cisco2505RptrGroup_ObjectIdentity = ObjectIdentity
cisco2505RptrGroup = _Cisco2505RptrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2, 2)
)
if mibBuilder.loadTexts:
    cisco2505RptrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisco2505RptrGroup.setDescription("The authoritative identity of the Cisco 2505 repeater port group.")
_Cisco2507RptrGroup_ObjectIdentity = ObjectIdentity
cisco2507RptrGroup = _Cisco2507RptrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2, 3)
)
if mibBuilder.loadTexts:
    cisco2507RptrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisco2507RptrGroup.setDescription("The authoritative identity of the Cisco 2507 repeater port group.")
_Cisco2516RptrGroup_ObjectIdentity = ObjectIdentity
cisco2516RptrGroup = _Cisco2516RptrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2, 4)
)
if mibBuilder.loadTexts:
    cisco2516RptrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cisco2516RptrGroup.setDescription("The authoritative identity of the Cisco 2516 repeater port group.")
_CiscoWsx5020RptrGroup_ObjectIdentity = ObjectIdentity
ciscoWsx5020RptrGroup = _CiscoWsx5020RptrGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 2, 5)
)
if mibBuilder.loadTexts:
    ciscoWsx5020RptrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWsx5020RptrGroup.setDescription("The authoritative identity of the wsx5020 repeater port group.")
_CiscoChipSets_ObjectIdentity = ObjectIdentity
ciscoChipSets = _CiscoChipSets_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 3)
)
if mibBuilder.loadTexts:
    ciscoChipSets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChipSets.setDescription("Numerous media-specific MIBS have an object, defined as an OBJECT IDENTIFIER, which is the identity of the chipset realizing the interface. Cisco-specific chipsets have their OBJECT IDENTIFIERS assigned under this subtree.")
_CiscoChipSetSaint1_ObjectIdentity = ObjectIdentity
ciscoChipSetSaint1 = _CiscoChipSetSaint1_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoChipSetSaint1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChipSetSaint1.setDescription("The identity of the Rev 1 SAINT ethernet chipset manufactured for cisco by LSI Logic.")
_CiscoChipSetSaint2_ObjectIdentity = ObjectIdentity
ciscoChipSetSaint2 = _CiscoChipSetSaint2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 3, 2)
)
if mibBuilder.loadTexts:
    ciscoChipSetSaint2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChipSetSaint2.setDescription("The identity of the Rev 2 SAINT ethernet chipset manufactured for cisco by LSI Logic.")
_CiscoChipSetSaint3_ObjectIdentity = ObjectIdentity
ciscoChipSetSaint3 = _CiscoChipSetSaint3_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 3, 3)
)
if mibBuilder.loadTexts:
    ciscoChipSetSaint3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChipSetSaint3.setDescription("The identity of the Rev 3 SAINT ethernet chipset manufactured for cisco by Plessey.")
_CiscoChipSetSaint4_ObjectIdentity = ObjectIdentity
ciscoChipSetSaint4 = _CiscoChipSetSaint4_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 11, 3, 4)
)
if mibBuilder.loadTexts:
    ciscoChipSetSaint4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoChipSetSaint4.setDescription("The identity of the Rev 4 SAINT ethernet chipset manufactured for cisco by Mitsubishi.")
_CiscoModules_ObjectIdentity = ObjectIdentity
ciscoModules = _CiscoModules_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12)
)
if mibBuilder.loadTexts:
    ciscoModules.setStatus("current")
if mibBuilder.loadTexts:
    ciscoModules.setDescription("ciscoModules provides a root object identifier from which MODULE-IDENTITY values may be assigned.")
_Lightstream_ObjectIdentity = ObjectIdentity
lightstream = _Lightstream_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 13)
)
if mibBuilder.loadTexts:
    lightstream.setStatus("current")
if mibBuilder.loadTexts:
    lightstream.setDescription("subtree reserved for use by Lightstream")
_Ciscoworks_ObjectIdentity = ObjectIdentity
ciscoworks = _Ciscoworks_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 14)
)
if mibBuilder.loadTexts:
    ciscoworks.setStatus("current")
if mibBuilder.loadTexts:
    ciscoworks.setDescription("ciscoworks provides a root object identifier beneath which mibs applicable to the CiscoWorks family of network management products are defined.")
_Newport_ObjectIdentity = ObjectIdentity
newport = _Newport_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 15)
)
if mibBuilder.loadTexts:
    newport.setStatus("current")
if mibBuilder.loadTexts:
    newport.setDescription("subtree reserved for use by the former Newport Systems Solutions, now a portion of the Access Business Unit.")
_CiscoPartnerProducts_ObjectIdentity = ObjectIdentity
ciscoPartnerProducts = _CiscoPartnerProducts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 16)
)
if mibBuilder.loadTexts:
    ciscoPartnerProducts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPartnerProducts.setDescription("ciscoPartnerProducts is the root OBJECT IDENTIFIER from which partner sysObjectID values may be assigned. Such sysObjectID values are composed of the ciscoPartnerProducts prefix, followed by a single identifier that is unique for each partner, followed by the value of sysObjectID of the Cisco product from which partner product is derived. Note that the chassisPartner MIB object defines the value of the identifier assigned to each partner.")
_CiscoPolicy_ObjectIdentity = ObjectIdentity
ciscoPolicy = _CiscoPolicy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 17)
)
if mibBuilder.loadTexts:
    ciscoPolicy.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPolicy.setDescription("ciscoPolicy is the root of the Cisco-assigned OID subtree for use with Policy Management.")
_CiscoPIB_ObjectIdentity = ObjectIdentity
ciscoPIB = _CiscoPIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 17, 2)
)
if mibBuilder.loadTexts:
    ciscoPIB.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPIB.setDescription("ciscoPIB is the root of the Cisco-assigned OID subtree for assignment to PIB (Policy Information Base) modules.")
_CiscoPolicyAuto_ObjectIdentity = ObjectIdentity
ciscoPolicyAuto = _CiscoPolicyAuto_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18)
)
if mibBuilder.loadTexts:
    ciscoPolicyAuto.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPolicyAuto.setDescription("ciscoPolicyAuto is the root of the Cisco-assigned OID subtree for OIDs which are automatically assigned for use in Policy Management.")
_CiscoPibToMib_ObjectIdentity = ObjectIdentity
ciscoPibToMib = _CiscoPibToMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 18, 2)
)
if mibBuilder.loadTexts:
    ciscoPibToMib.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPibToMib.setDescription("ciscoPibToMib is the root of the Cisco-assigned OID subtree for MIBs which are algorithmically generated/translated from Cisco PIBs with OIDs assigned under the ciscoPIB subtree. These generated MIBs allow management entities (other the current Policy Server) to read the downloaded policy. By convention, for PIB 'ciscoPIB.x', the generated MIB shall have the name 'ciscoPibToMib.x'.")
_CiscoDomains_ObjectIdentity = ObjectIdentity
ciscoDomains = _CiscoDomains_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19)
)
if mibBuilder.loadTexts:
    ciscoDomains.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDomains.setDescription("ciscoDomains provides a root object identifier from which different transport mapping values may be assigned.")
_CiscoTDomains_ObjectIdentity = ObjectIdentity
ciscoTDomains = _CiscoTDomains_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999)
)
_CiscoTDomainUdpIpv4_ObjectIdentity = ObjectIdentity
ciscoTDomainUdpIpv4 = _CiscoTDomainUdpIpv4_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 1)
)
if mibBuilder.loadTexts:
    ciscoTDomainUdpIpv4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainUdpIpv4.setDescription("The UDP over IPv4 transport domain. The corresponding transport address is of type CiscoTAddressIPv4.")
_CiscoTDomainUdpIpv6_ObjectIdentity = ObjectIdentity
ciscoTDomainUdpIpv6 = _CiscoTDomainUdpIpv6_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 2)
)
if mibBuilder.loadTexts:
    ciscoTDomainUdpIpv6.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainUdpIpv6.setDescription("The UDP over IPv6 transport domain. The corresponding transport address is of type CiscoTAddressIPv6 for global IPv6 addresses and CiscoTAddressIPv6s for scoped IPv6 addresses.")
_CiscoTDomainTcpIpv4_ObjectIdentity = ObjectIdentity
ciscoTDomainTcpIpv4 = _CiscoTDomainTcpIpv4_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 3)
)
if mibBuilder.loadTexts:
    ciscoTDomainTcpIpv4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainTcpIpv4.setDescription("The TCP over IPv4 transport domain. The corresponding transport address is of type CiscoTAddressIPv4.")
_CiscoTDomainTcpIpv6_ObjectIdentity = ObjectIdentity
ciscoTDomainTcpIpv6 = _CiscoTDomainTcpIpv6_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 4)
)
if mibBuilder.loadTexts:
    ciscoTDomainTcpIpv6.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainTcpIpv6.setDescription("The TCP over IPv6 transport domain. The corresponding transport address is of type CiscoTAddressIPv6 for global IPv6 addresses and CiscoTAddressIPv6s for scoped IPv6 addresses.")
_CiscoTDomainLocal_ObjectIdentity = ObjectIdentity
ciscoTDomainLocal = _CiscoTDomainLocal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 5)
)
if mibBuilder.loadTexts:
    ciscoTDomainLocal.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainLocal.setDescription("The Posix Local IPC transport domain. The corresponding transport address is of type CiscoTAddressLocal. The Posix Local IPC transport domain incorporates the well known UNIX domain sockets.")
_CiscoTDomainClns_ObjectIdentity = ObjectIdentity
ciscoTDomainClns = _CiscoTDomainClns_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 6)
)
if mibBuilder.loadTexts:
    ciscoTDomainClns.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainClns.setDescription("The CLNS transport domain. The corresponding transport address is of type CiscoTAddressOSI.")
_CiscoTDomainCons_ObjectIdentity = ObjectIdentity
ciscoTDomainCons = _CiscoTDomainCons_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 7)
)
if mibBuilder.loadTexts:
    ciscoTDomainCons.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainCons.setDescription("The CONS transport domain. The corresponding transport address is of type CiscoTAddressOSI.")
_CiscoTDomainDdp_ObjectIdentity = ObjectIdentity
ciscoTDomainDdp = _CiscoTDomainDdp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 8)
)
if mibBuilder.loadTexts:
    ciscoTDomainDdp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainDdp.setDescription("The DDP transport domain. The corresponding transport address is of type CiscoTAddressNBP.")
_CiscoTDomainIpx_ObjectIdentity = ObjectIdentity
ciscoTDomainIpx = _CiscoTDomainIpx_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 9)
)
if mibBuilder.loadTexts:
    ciscoTDomainIpx.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainIpx.setDescription("The IPX transport domain. The corresponding transport address is of type CiscoTAddressIPX.")
_CiscoTDomainSctpIpv4_ObjectIdentity = ObjectIdentity
ciscoTDomainSctpIpv4 = _CiscoTDomainSctpIpv4_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 10)
)
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv4.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv4.setReference("RFC 2960 - Stream Control Transmission Protocol. R. Stewart, Q. Xie, K. Morneault, C. Sharp, H. Schwarzbauer, T. Taylor, I. Rytina, M. Kalla, L. Zhang, V. Paxson. October 2000.")
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv4.setDescription("The SCTP over IPv4 transport domain. The corresponding transport address is of type CiscoTAddressIPv4.")
_CiscoTDomainSctpIpv6_ObjectIdentity = ObjectIdentity
ciscoTDomainSctpIpv6 = _CiscoTDomainSctpIpv6_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 19, 99999, 11)
)
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv6.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv6.setReference("RFC 2960 - Stream Control Transmission Protocol. R. Stewart, Q. Xie, K. Morneault, C. Sharp, H. Schwarzbauer, T. Taylor, I. Rytina, M. Kalla, L. Zhang, V. Paxson. October 2000.")
if mibBuilder.loadTexts:
    ciscoTDomainSctpIpv6.setDescription("The SCTP over IPv6 transport domain. The corresponding transport address is of type CiscoTAddressIPv6 for global IPv6 addresses and CiscoTAddressIPv6s for scoped IPv6 addresses.")
_CiscoCIB_ObjectIdentity = ObjectIdentity
ciscoCIB = _CiscoCIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 20)
)
if mibBuilder.loadTexts:
    ciscoCIB.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCIB.setDescription("ciscoCIB is the root of the Cisco-assigned OID subtree for assignment to MIB modules describing managed objects that part of the CPE automatic configuration framework.")
_CiscoCibMmiGroup_ObjectIdentity = ObjectIdentity
ciscoCibMmiGroup = _CiscoCibMmiGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 20, 1)
)
if mibBuilder.loadTexts:
    ciscoCibMmiGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCibMmiGroup.setDescription("ciscoCibMmiGroup is the root of the Cisco-assigned OID subtree for assignment to MIB modules describing managed objects supporting the Modem Management Interface (MMI), the interface that facilitates CPE automatic configuration.")
_CiscoCibProvGroup_ObjectIdentity = ObjectIdentity
ciscoCibProvGroup = _CiscoCibProvGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 20, 2)
)
if mibBuilder.loadTexts:
    ciscoCibProvGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCibProvGroup.setDescription("ciscoCibStoreGroup is the root of the Cisco-assigned OID subtree for assignment to MIB modules describing managed objects contributing to the Configuration Information Base (CIB).")
_CiscoPKI_ObjectIdentity = ObjectIdentity
ciscoPKI = _CiscoPKI_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 21)
)
if mibBuilder.loadTexts:
    ciscoPKI.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPKI.setDescription("ciscoPKI is the root of cisco-assigned OID subtree for PKI Certificate Policies and Certificate Extensions.")
_CiscoLDAP_ObjectIdentity = ObjectIdentity
ciscoLDAP = _CiscoLDAP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 22)
)
if mibBuilder.loadTexts:
    ciscoLDAP.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLDAP.setDescription("ciscoLDAP is the root of the Cisco-assigned OID subtree for assignment to LDAP (Lightweight Directory Access Protocol) modules.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SMI",
    **{"cisco": cisco,
       "ciscoProducts": ciscoProducts,
       "local": local,
       "temporary": temporary,
       "pakmon": pakmon,
       "workgroup": workgroup,
       "otherEnterprises": otherEnterprises,
       "ciscoSB": ciscoSB,
       "ciscoSMB": ciscoSMB,
       "ciscoAgentCapability": ciscoAgentCapability,
       "ciscoConfig": ciscoConfig,
       "ciscoMgmt": ciscoMgmt,
       "ciscoExperiment": ciscoExperiment,
       "ciscoAdmin": ciscoAdmin,
       "ciscoProxy": ciscoProxy,
       "ciscoPartyProxy": ciscoPartyProxy,
       "ciscoContextProxy": ciscoContextProxy,
       "ciscoRptrGroupObjectID": ciscoRptrGroupObjectID,
       "ciscoUnknownRptrGroup": ciscoUnknownRptrGroup,
       "cisco2505RptrGroup": cisco2505RptrGroup,
       "cisco2507RptrGroup": cisco2507RptrGroup,
       "cisco2516RptrGroup": cisco2516RptrGroup,
       "ciscoWsx5020RptrGroup": ciscoWsx5020RptrGroup,
       "ciscoChipSets": ciscoChipSets,
       "ciscoChipSetSaint1": ciscoChipSetSaint1,
       "ciscoChipSetSaint2": ciscoChipSetSaint2,
       "ciscoChipSetSaint3": ciscoChipSetSaint3,
       "ciscoChipSetSaint4": ciscoChipSetSaint4,
       "ciscoModules": ciscoModules,
       "lightstream": lightstream,
       "ciscoworks": ciscoworks,
       "newport": newport,
       "ciscoPartnerProducts": ciscoPartnerProducts,
       "ciscoPolicy": ciscoPolicy,
       "ciscoPIB": ciscoPIB,
       "ciscoPolicyAuto": ciscoPolicyAuto,
       "ciscoPibToMib": ciscoPibToMib,
       "ciscoDomains": ciscoDomains,
       "ciscoTDomains": ciscoTDomains,
       "ciscoTDomainUdpIpv4": ciscoTDomainUdpIpv4,
       "ciscoTDomainUdpIpv6": ciscoTDomainUdpIpv6,
       "ciscoTDomainTcpIpv4": ciscoTDomainTcpIpv4,
       "ciscoTDomainTcpIpv6": ciscoTDomainTcpIpv6,
       "ciscoTDomainLocal": ciscoTDomainLocal,
       "ciscoTDomainClns": ciscoTDomainClns,
       "ciscoTDomainCons": ciscoTDomainCons,
       "ciscoTDomainDdp": ciscoTDomainDdp,
       "ciscoTDomainIpx": ciscoTDomainIpx,
       "ciscoTDomainSctpIpv4": ciscoTDomainSctpIpv4,
       "ciscoTDomainSctpIpv6": ciscoTDomainSctpIpv6,
       "ciscoCIB": ciscoCIB,
       "ciscoCibMmiGroup": ciscoCibMmiGroup,
       "ciscoCibProvGroup": ciscoCibProvGroup,
       "ciscoPKI": ciscoPKI,
       "ciscoLDAP": ciscoLDAP}
)
