# SNMP MIB module (CISCO-SCAS-BB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PCUBE-ENGAGE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:52 2026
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

(linkIndex,
 linkModuleIndex,
 pmoduleIndex,
 spvIndex) = mibBuilder.importSymbols(
    "PCUBE-SE-MIB",
    "linkIndex",
    "linkModuleIndex",
    "pmoduleIndex",
    "spvIndex")

(pcubeModules,
 pcubeWorkgroup) = mibBuilder.importSymbols(
    "PCUBE-SMI",
    "pcubeModules",
    "pcubeWorkgroup")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

pcubeEngageMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4)
)
if mibBuilder.loadTexts:
    pcubeEngageMIB.setRevisions(
        ("2006-05-10 00:00",
         "2004-12-21 00:00",
         "2004-07-01 00:00",
         "2002-07-03 20:00")
    )
if mibBuilder.loadTexts:
    pcubeEngageMIB.setLastUpdated("200605100000Z")
if mibBuilder.loadTexts:
    pcubeEngageMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    pcubeEngageMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sce@cisco.com")
if mibBuilder.loadTexts:
    pcubeEngageMIB.setDescription("Main SNMP MIB for Cisco SCAS BB application which runs over Service Control Engine devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_PcubeEngageConformance_ObjectIdentity = ObjectIdentity
pcubeEngageConformance = _PcubeEngageConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3)
)
_PcubeEngageGroups_ObjectIdentity = ObjectIdentity
pcubeEngageGroups = _PcubeEngageGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 1)
)
_PcubeEngageCompliances_ObjectIdentity = ObjectIdentity
pcubeEngageCompliances = _PcubeEngageCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 2)
)
_PcubeEngageObjs_ObjectIdentity = ObjectIdentity
pcubeEngageObjs = _PcubeEngageObjs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2)
)
_ServiceGrp_ObjectIdentity = ObjectIdentity
serviceGrp = _ServiceGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 1)
)
_ServiceTable_ObjectIdentity = ObjectIdentity
serviceTable = _ServiceTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 1, 1)
)
_LinkGrp_ObjectIdentity = ObjectIdentity
linkGrp = _LinkGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2)
)
_LinkServiceUsageTable_Object = MibTable
linkServiceUsageTable = _LinkServiceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1)
)
if mibBuilder.loadTexts:
    linkServiceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageTable.setDescription("The Link Service-usage table provides information per link per global-scope service-counter.")
_LinkServiceUsageEntry_Object = MibTableRow
linkServiceUsageEntry = _LinkServiceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1)
)
linkServiceUsageEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "linkModuleIndex"),
    (0, "PCUBE-SE-MIB", "linkIndex"),
    (0, "CISCO-SCAS-BB-MIB", "globalScopeServiceCounterIndex"),
)
if mibBuilder.loadTexts:
    linkServiceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageEntry.setDescription("A linkServiceUsageTable entry.")
_LinkServiceUsageUpVolume_Type = Counter32
_LinkServiceUsageUpVolume_Object = MibTableColumn
linkServiceUsageUpVolume = _LinkServiceUsageUpVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 1),
    _LinkServiceUsageUpVolume_Type()
)
linkServiceUsageUpVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageUpVolume.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageUpVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    linkServiceUsageUpVolume.setDescription("The link service-counter upstream volume.")
_LinkServiceUsageDownVolume_Type = Counter32
_LinkServiceUsageDownVolume_Object = MibTableColumn
linkServiceUsageDownVolume = _LinkServiceUsageDownVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 2),
    _LinkServiceUsageDownVolume_Type()
)
linkServiceUsageDownVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageDownVolume.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageDownVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    linkServiceUsageDownVolume.setDescription("The link service-counter downstream volume.")
_LinkServiceUsageNumSessions_Type = Counter32
_LinkServiceUsageNumSessions_Object = MibTableColumn
linkServiceUsageNumSessions = _LinkServiceUsageNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 3),
    _LinkServiceUsageNumSessions_Type()
)
linkServiceUsageNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageNumSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    linkServiceUsageNumSessions.setDescription("The link service-counter.")
_LinkServiceUsageDuration_Type = Counter32
_LinkServiceUsageDuration_Object = MibTableColumn
linkServiceUsageDuration = _LinkServiceUsageDuration_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 4),
    _LinkServiceUsageDuration_Type()
)
linkServiceUsageDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageDuration.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    linkServiceUsageDuration.setDescription("The link service-counter aggregated session duration.")
_LinkServiceUsageConcurrentSessions_Type = Counter32
_LinkServiceUsageConcurrentSessions_Object = MibTableColumn
linkServiceUsageConcurrentSessions = _LinkServiceUsageConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 5),
    _LinkServiceUsageConcurrentSessions_Type()
)
linkServiceUsageConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageConcurrentSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    linkServiceUsageConcurrentSessions.setDescription("The link service-counter concurrent sessions.")
_LinkServiceUsageActiveSubscribers_Type = Counter32
_LinkServiceUsageActiveSubscribers_Object = MibTableColumn
linkServiceUsageActiveSubscribers = _LinkServiceUsageActiveSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 6),
    _LinkServiceUsageActiveSubscribers_Type()
)
linkServiceUsageActiveSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUsageActiveSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUsageActiveSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    linkServiceUsageActiveSubscribers.setDescription("The link service-counter amount of active subscribers.")
_LinkServiceUpDroppedPackets_Type = Counter32
_LinkServiceUpDroppedPackets_Object = MibTableColumn
linkServiceUpDroppedPackets = _LinkServiceUpDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 7),
    _LinkServiceUpDroppedPackets_Type()
)
linkServiceUpDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUpDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUpDroppedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    linkServiceUpDroppedPackets.setDescription("The link service-counter number of dropped packets on the upstream, when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_LinkServiceDownDroppedPackets_Type = Counter32
_LinkServiceDownDroppedPackets_Object = MibTableColumn
linkServiceDownDroppedPackets = _LinkServiceDownDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 8),
    _LinkServiceDownDroppedPackets_Type()
)
linkServiceDownDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceDownDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceDownDroppedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    linkServiceDownDroppedPackets.setDescription("The link service-counter number of dropped packets on the downstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_LinkServiceUpDroppedBytes_Type = Counter32
_LinkServiceUpDroppedBytes_Object = MibTableColumn
linkServiceUpDroppedBytes = _LinkServiceUpDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 9),
    _LinkServiceUpDroppedBytes_Type()
)
linkServiceUpDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceUpDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceUpDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    linkServiceUpDroppedBytes.setDescription("The link service-counter number of dropped bytes on the upstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_LinkServiceDownDroppedBytes_Type = Counter32
_LinkServiceDownDroppedBytes_Object = MibTableColumn
linkServiceDownDroppedBytes = _LinkServiceDownDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 2, 1, 1, 10),
    _LinkServiceDownDroppedBytes_Type()
)
linkServiceDownDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    linkServiceDownDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    linkServiceDownDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    linkServiceDownDroppedBytes.setDescription("The link service-counter number of dropped bytes on the downstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_PackageGrp_ObjectIdentity = ObjectIdentity
packageGrp = _PackageGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3)
)
_PackageCounterTable_Object = MibTable
packageCounterTable = _PackageCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1)
)
if mibBuilder.loadTexts:
    packageCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterTable.setDescription("This table provides information per each package-counter configured into the system.")
_PackageCounterEntry_Object = MibTableRow
packageCounterEntry = _PackageCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1, 1)
)
packageCounterEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "CISCO-SCAS-BB-MIB", "packageCounterIndex"),
)
if mibBuilder.loadTexts:
    packageCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterEntry.setDescription("A packageCounterTable entry.")


class _PackageCounterIndex_Type(Integer32):
    """Custom type packageCounterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PackageCounterIndex_Type.__name__ = "Integer32"
_PackageCounterIndex_Object = MibTableColumn
packageCounterIndex = _PackageCounterIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1, 1, 1),
    _PackageCounterIndex_Type()
)
packageCounterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    packageCounterIndex.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterIndex.setDescription("The package-counter index.")


class _PackageCounterStatus_Type(Integer32):
    """Custom type packageCounterStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_PackageCounterStatus_Type.__name__ = "Integer32"
_PackageCounterStatus_Object = MibTableColumn
packageCounterStatus = _PackageCounterStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1, 1, 2),
    _PackageCounterStatus_Type()
)
packageCounterStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageCounterStatus.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterStatus.setDescription("The package-counter status.")
_PackageCounterName_Type = SnmpAdminString
_PackageCounterName_Object = MibTableColumn
packageCounterName = _PackageCounterName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1, 1, 3),
    _PackageCounterName_Type()
)
packageCounterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageCounterName.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterName.setDescription("The name of the package-counter.")
_PackageCounterActiveSubscribers_Type = Counter32
_PackageCounterActiveSubscribers_Object = MibTableColumn
packageCounterActiveSubscribers = _PackageCounterActiveSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 1, 1, 4),
    _PackageCounterActiveSubscribers_Type()
)
packageCounterActiveSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageCounterActiveSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    packageCounterActiveSubscribers.setDescription("The total amount of active subscribers of the package-counter.")
_PackageServiceUsageTable_Object = MibTable
packageServiceUsageTable = _PackageServiceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2)
)
if mibBuilder.loadTexts:
    packageServiceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageTable.setDescription("The Package Service Usage table contains counters per package-counter per global-scope service-counter.")
_PackageServiceUsageEntry_Object = MibTableRow
packageServiceUsageEntry = _PackageServiceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1)
)
packageServiceUsageEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "CISCO-SCAS-BB-MIB", "packageCounterIndex"),
    (0, "CISCO-SCAS-BB-MIB", "globalScopeServiceCounterIndex"),
)
if mibBuilder.loadTexts:
    packageServiceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageEntry.setDescription("A packageServiceUsageTable entry.")
_PackageServiceUsageUpVolume_Type = Counter32
_PackageServiceUsageUpVolume_Object = MibTableColumn
packageServiceUsageUpVolume = _PackageServiceUsageUpVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 1),
    _PackageServiceUsageUpVolume_Type()
)
packageServiceUsageUpVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageUpVolume.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageUpVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    packageServiceUsageUpVolume.setDescription("The package-counter service-counter upstream volume.")
_PackageServiceUsageDownVolume_Type = Counter32
_PackageServiceUsageDownVolume_Object = MibTableColumn
packageServiceUsageDownVolume = _PackageServiceUsageDownVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 2),
    _PackageServiceUsageDownVolume_Type()
)
packageServiceUsageDownVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageDownVolume.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageDownVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    packageServiceUsageDownVolume.setDescription("The package-counter service-counter downstream volume.")
_PackageServiceUsageNumSessions_Type = Counter32
_PackageServiceUsageNumSessions_Object = MibTableColumn
packageServiceUsageNumSessions = _PackageServiceUsageNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 3),
    _PackageServiceUsageNumSessions_Type()
)
packageServiceUsageNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageNumSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    packageServiceUsageNumSessions.setDescription("The package-counter service-counter number of sessions.")
_PackageServiceUsageDuration_Type = Counter32
_PackageServiceUsageDuration_Object = MibTableColumn
packageServiceUsageDuration = _PackageServiceUsageDuration_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 4),
    _PackageServiceUsageDuration_Type()
)
packageServiceUsageDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageDuration.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    packageServiceUsageDuration.setDescription("The package-counter service-counter aggregated session duration.")
_PackageServiceUsageConcurrentSessions_Type = Counter32
_PackageServiceUsageConcurrentSessions_Object = MibTableColumn
packageServiceUsageConcurrentSessions = _PackageServiceUsageConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 5),
    _PackageServiceUsageConcurrentSessions_Type()
)
packageServiceUsageConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageConcurrentSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    packageServiceUsageConcurrentSessions.setDescription("The package-counter service-counter concurrent sessions.")
_PackageServiceUsageActiveSubscribers_Type = Counter32
_PackageServiceUsageActiveSubscribers_Object = MibTableColumn
packageServiceUsageActiveSubscribers = _PackageServiceUsageActiveSubscribers_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 6),
    _PackageServiceUsageActiveSubscribers_Type()
)
packageServiceUsageActiveSubscribers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUsageActiveSubscribers.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUsageActiveSubscribers.setUnits("subscribers")
if mibBuilder.loadTexts:
    packageServiceUsageActiveSubscribers.setDescription("The package-counter service-counter amount of active subscribers.")
_PackageServiceUpDroppedPackets_Type = Counter32
_PackageServiceUpDroppedPackets_Object = MibTableColumn
packageServiceUpDroppedPackets = _PackageServiceUpDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 7),
    _PackageServiceUpDroppedPackets_Type()
)
packageServiceUpDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUpDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUpDroppedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    packageServiceUpDroppedPackets.setDescription("The package-counter service number of dropped packets on the upstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_PackageServiceDownDroppedPackets_Type = Counter32
_PackageServiceDownDroppedPackets_Object = MibTableColumn
packageServiceDownDroppedPackets = _PackageServiceDownDroppedPackets_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 8),
    _PackageServiceDownDroppedPackets_Type()
)
packageServiceDownDroppedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceDownDroppedPackets.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceDownDroppedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    packageServiceDownDroppedPackets.setDescription("The package-counter service number of dropped packets on the downstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_PackageServiceUpDroppedBytes_Type = Counter32
_PackageServiceUpDroppedBytes_Object = MibTableColumn
packageServiceUpDroppedBytes = _PackageServiceUpDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 9),
    _PackageServiceUpDroppedBytes_Type()
)
packageServiceUpDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceUpDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceUpDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    packageServiceUpDroppedBytes.setDescription("The package-counter service number of dropped bytes on the upstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_PackageServiceDownDroppedBytes_Type = Counter32
_PackageServiceDownDroppedBytes_Object = MibTableColumn
packageServiceDownDroppedBytes = _PackageServiceDownDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 3, 2, 1, 10),
    _PackageServiceDownDroppedBytes_Type()
)
packageServiceDownDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    packageServiceDownDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    packageServiceDownDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    packageServiceDownDroppedBytes.setDescription("The package-counter service number of dropped bytes on the downstream when accelerate packet drop is enabled this counter will always return 0xFFFFFFFF.")
_SubscriberGrp_ObjectIdentity = ObjectIdentity
subscriberGrp = _SubscriberGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4)
)
_SubscribersTable_Object = MibTable
subscribersTable = _SubscribersTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 1)
)
if mibBuilder.loadTexts:
    subscribersTable.setStatus("current")
if mibBuilder.loadTexts:
    subscribersTable.setDescription("This table provides information for each subscriber.")
_SubscribersEntry_Object = MibTableRow
subscribersEntry = _SubscribersEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 1, 1)
)
subscribersEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "spvIndex"),
)
if mibBuilder.loadTexts:
    subscribersEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscribersEntry.setDescription("A subscribersTable entry.")


class _SubscriberPackageIndex_Type(Integer32):
    """Custom type subscriberPackageIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_SubscriberPackageIndex_Type.__name__ = "Integer32"
_SubscriberPackageIndex_Object = MibTableColumn
subscriberPackageIndex = _SubscriberPackageIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 1, 1, 1),
    _SubscriberPackageIndex_Type()
)
subscriberPackageIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberPackageIndex.setStatus("current")
if mibBuilder.loadTexts:
    subscriberPackageIndex.setDescription("The subscriber package index.")
_SubscriberServiceUsageTable_Object = MibTable
subscriberServiceUsageTable = _SubscriberServiceUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2)
)
if mibBuilder.loadTexts:
    subscriberServiceUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageTable.setDescription("This table provides information for each subscriber for each subscriber-scope service-counter.")
_SubscriberServiceUsageEntry_Object = MibTableRow
subscriberServiceUsageEntry = _SubscriberServiceUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2, 1)
)
subscriberServiceUsageEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "PCUBE-SE-MIB", "spvIndex"),
    (0, "CISCO-SCAS-BB-MIB", "subscriberScopeServiceCounterIndex"),
)
if mibBuilder.loadTexts:
    subscriberServiceUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageEntry.setDescription("A subscriberServiceUsageTable entry.")
_SubscriberServiceUsageUpVolume_Type = Counter32
_SubscriberServiceUsageUpVolume_Object = MibTableColumn
subscriberServiceUsageUpVolume = _SubscriberServiceUsageUpVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2, 1, 1),
    _SubscriberServiceUsageUpVolume_Type()
)
subscriberServiceUsageUpVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberServiceUsageUpVolume.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageUpVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    subscriberServiceUsageUpVolume.setDescription("The upstream volume.")
_SubscriberServiceUsageDownVolume_Type = Counter32
_SubscriberServiceUsageDownVolume_Object = MibTableColumn
subscriberServiceUsageDownVolume = _SubscriberServiceUsageDownVolume_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2, 1, 2),
    _SubscriberServiceUsageDownVolume_Type()
)
subscriberServiceUsageDownVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberServiceUsageDownVolume.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageDownVolume.setUnits("KBytes")
if mibBuilder.loadTexts:
    subscriberServiceUsageDownVolume.setDescription("The downstream volume.")


class _SubscriberServiceUsageNumSessions_Type(Integer32):
    """Custom type subscriberServiceUsageNumSessions based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SubscriberServiceUsageNumSessions_Type.__name__ = "Integer32"
_SubscriberServiceUsageNumSessions_Object = MibTableColumn
subscriberServiceUsageNumSessions = _SubscriberServiceUsageNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2, 1, 3),
    _SubscriberServiceUsageNumSessions_Type()
)
subscriberServiceUsageNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberServiceUsageNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageNumSessions.setUnits("sessions")
if mibBuilder.loadTexts:
    subscriberServiceUsageNumSessions.setDescription("The number of sessions.")


class _SubscriberServiceUsageDuration_Type(Integer32):
    """Custom type subscriberServiceUsageDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_SubscriberServiceUsageDuration_Type.__name__ = "Integer32"
_SubscriberServiceUsageDuration_Object = MibTableColumn
subscriberServiceUsageDuration = _SubscriberServiceUsageDuration_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 4, 2, 1, 4),
    _SubscriberServiceUsageDuration_Type()
)
subscriberServiceUsageDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberServiceUsageDuration.setStatus("current")
if mibBuilder.loadTexts:
    subscriberServiceUsageDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    subscriberServiceUsageDuration.setDescription("Aggregated session duration.")
_ServiceCounterGrp_ObjectIdentity = ObjectIdentity
serviceCounterGrp = _ServiceCounterGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5)
)
_GlobalScopeServiceCounterTable_Object = MibTable
globalScopeServiceCounterTable = _GlobalScopeServiceCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 1)
)
if mibBuilder.loadTexts:
    globalScopeServiceCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    globalScopeServiceCounterTable.setDescription("The Global-scope Service-counter table consists of data regarding each service-counter configured into the system, used by the link and package entries.")
_GlobalScopeServiceCounterEntry_Object = MibTableRow
globalScopeServiceCounterEntry = _GlobalScopeServiceCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 1, 1)
)
globalScopeServiceCounterEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "CISCO-SCAS-BB-MIB", "globalScopeServiceCounterIndex"),
)
if mibBuilder.loadTexts:
    globalScopeServiceCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    globalScopeServiceCounterEntry.setDescription("A globalScopeServiceCounterEntry entry.")


class _GlobalScopeServiceCounterIndex_Type(Integer32):
    """Custom type globalScopeServiceCounterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_GlobalScopeServiceCounterIndex_Type.__name__ = "Integer32"
_GlobalScopeServiceCounterIndex_Object = MibTableColumn
globalScopeServiceCounterIndex = _GlobalScopeServiceCounterIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 1, 1, 1),
    _GlobalScopeServiceCounterIndex_Type()
)
globalScopeServiceCounterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    globalScopeServiceCounterIndex.setStatus("current")
if mibBuilder.loadTexts:
    globalScopeServiceCounterIndex.setDescription("The global-scope service-counter index.")


class _GlobalScopeServiceCounterStatus_Type(Integer32):
    """Custom type globalScopeServiceCounterStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_GlobalScopeServiceCounterStatus_Type.__name__ = "Integer32"
_GlobalScopeServiceCounterStatus_Object = MibTableColumn
globalScopeServiceCounterStatus = _GlobalScopeServiceCounterStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 1, 1, 2),
    _GlobalScopeServiceCounterStatus_Type()
)
globalScopeServiceCounterStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalScopeServiceCounterStatus.setStatus("current")
if mibBuilder.loadTexts:
    globalScopeServiceCounterStatus.setDescription("The global-scope service-counter status.")
_GlobalScopeServiceCounterName_Type = SnmpAdminString
_GlobalScopeServiceCounterName_Object = MibTableColumn
globalScopeServiceCounterName = _GlobalScopeServiceCounterName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 1, 1, 3),
    _GlobalScopeServiceCounterName_Type()
)
globalScopeServiceCounterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    globalScopeServiceCounterName.setStatus("current")
if mibBuilder.loadTexts:
    globalScopeServiceCounterName.setDescription("The name of the global-scope service-counter.")
_SubscriberScopeServiceCounterTable_Object = MibTable
subscriberScopeServiceCounterTable = _SubscriberScopeServiceCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 2)
)
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterTable.setDescription("The Subscriber-Scope Service-counter table consists of data regarding each service-counter definition configured into the system, used by the subscriber entries.")
_SubscriberScopeServiceCounterEntry_Object = MibTableRow
subscriberScopeServiceCounterEntry = _SubscriberScopeServiceCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 2, 1)
)
subscriberScopeServiceCounterEntry.setIndexNames(
    (0, "PCUBE-SE-MIB", "pmoduleIndex"),
    (0, "CISCO-SCAS-BB-MIB", "subscriberScopeServiceCounterIndex"),
)
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterEntry.setDescription("A subscriberScopeServiceCounterEntry entry.")


class _SubscriberScopeServiceCounterIndex_Type(Integer32):
    """Custom type subscriberScopeServiceCounterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_SubscriberScopeServiceCounterIndex_Type.__name__ = "Integer32"
_SubscriberScopeServiceCounterIndex_Object = MibTableColumn
subscriberScopeServiceCounterIndex = _SubscriberScopeServiceCounterIndex_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 2, 1, 1),
    _SubscriberScopeServiceCounterIndex_Type()
)
subscriberScopeServiceCounterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterIndex.setStatus("current")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterIndex.setDescription("The subscriber-scope service-counter index.")


class _SubscriberScopeServiceCounterStatus_Type(Integer32):
    """Custom type subscriberScopeServiceCounterStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_SubscriberScopeServiceCounterStatus_Type.__name__ = "Integer32"
_SubscriberScopeServiceCounterStatus_Object = MibTableColumn
subscriberScopeServiceCounterStatus = _SubscriberScopeServiceCounterStatus_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 2, 1, 2),
    _SubscriberScopeServiceCounterStatus_Type()
)
subscriberScopeServiceCounterStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterStatus.setStatus("current")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterStatus.setDescription("The subscriber-scope service-counter status.")
_SubscriberScopeServiceCounterName_Type = SnmpAdminString
_SubscriberScopeServiceCounterName_Object = MibTableColumn
subscriberScopeServiceCounterName = _SubscriberScopeServiceCounterName_Object(
    (1, 3, 6, 1, 4, 1, 5655, 4, 2, 5, 2, 1, 3),
    _SubscriberScopeServiceCounterName_Type()
)
subscriberScopeServiceCounterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterName.setStatus("current")
if mibBuilder.loadTexts:
    subscriberScopeServiceCounterName.setDescription("The name of the subscriber-scope service-counter.")

# Managed Objects groups

pcubeLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 1, 2)
)
pcubeLinkGroup.setObjects(
      *(("CISCO-SCAS-BB-MIB", "linkServiceUsageUpVolume"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUsageDownVolume"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUsageNumSessions"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUsageDuration"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUsageConcurrentSessions"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUsageActiveSubscribers"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUpDroppedPackets"),
        ("CISCO-SCAS-BB-MIB", "linkServiceDownDroppedPackets"),
        ("CISCO-SCAS-BB-MIB", "linkServiceUpDroppedBytes"),
        ("CISCO-SCAS-BB-MIB", "linkServiceDownDroppedBytes"))
)
if mibBuilder.loadTexts:
    pcubeLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeLinkGroup.setDescription("Link related inforamtion.")

pcubePackageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 1, 3)
)
pcubePackageGroup.setObjects(
      *(("CISCO-SCAS-BB-MIB", "packageCounterStatus"),
        ("CISCO-SCAS-BB-MIB", "packageCounterName"),
        ("CISCO-SCAS-BB-MIB", "packageCounterActiveSubscribers"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageUpVolume"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageDownVolume"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageNumSessions"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageDuration"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageConcurrentSessions"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUsageActiveSubscribers"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUpDroppedPackets"),
        ("CISCO-SCAS-BB-MIB", "packageServiceDownDroppedPackets"),
        ("CISCO-SCAS-BB-MIB", "packageServiceUpDroppedBytes"),
        ("CISCO-SCAS-BB-MIB", "packageServiceDownDroppedBytes"))
)
if mibBuilder.loadTexts:
    pcubePackageGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubePackageGroup.setDescription("Package related information.")

pcubeSubscriberGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 1, 4)
)
pcubeSubscriberGroup.setObjects(
      *(("CISCO-SCAS-BB-MIB", "subscriberPackageIndex"),
        ("CISCO-SCAS-BB-MIB", "subscriberServiceUsageUpVolume"),
        ("CISCO-SCAS-BB-MIB", "subscriberServiceUsageDownVolume"),
        ("CISCO-SCAS-BB-MIB", "subscriberServiceUsageNumSessions"),
        ("CISCO-SCAS-BB-MIB", "subscriberServiceUsageDuration"))
)
if mibBuilder.loadTexts:
    pcubeSubscriberGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeSubscriberGroup.setDescription("Subscriber related information.")

pcubeServiceCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 1, 5)
)
pcubeServiceCounterGroup.setObjects(
      *(("CISCO-SCAS-BB-MIB", "globalScopeServiceCounterStatus"),
        ("CISCO-SCAS-BB-MIB", "globalScopeServiceCounterName"),
        ("CISCO-SCAS-BB-MIB", "subscriberScopeServiceCounterStatus"),
        ("CISCO-SCAS-BB-MIB", "subscriberScopeServiceCounterName"))
)
if mibBuilder.loadTexts:
    pcubeServiceCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    pcubeServiceCounterGroup.setDescription("Service related information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

pcubeEngageCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 5655, 2, 4, 3, 2, 1)
)
pcubeEngageCompliance.setObjects(
      *(("CISCO-SCAS-BB-MIB", "pcubeLinkGroup"),
        ("CISCO-SCAS-BB-MIB", "pcubePackageGroup"),
        ("CISCO-SCAS-BB-MIB", "pcubeSubscriberGroup"),
        ("CISCO-SCAS-BB-MIB", "pcubeServiceCounterGroup"))
)
if mibBuilder.loadTexts:
    pcubeEngageCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pcubeEngageCompliance.setDescription("A compliance statement defined in this MIB module, for SCABB SNMP agents.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SCAS-BB-MIB",
    **{"pcubeEngageMIB": pcubeEngageMIB,
       "pcubeEngageConformance": pcubeEngageConformance,
       "pcubeEngageGroups": pcubeEngageGroups,
       "pcubeLinkGroup": pcubeLinkGroup,
       "pcubePackageGroup": pcubePackageGroup,
       "pcubeSubscriberGroup": pcubeSubscriberGroup,
       "pcubeServiceCounterGroup": pcubeServiceCounterGroup,
       "pcubeEngageCompliances": pcubeEngageCompliances,
       "pcubeEngageCompliance": pcubeEngageCompliance,
       "pcubeEngageObjs": pcubeEngageObjs,
       "serviceGrp": serviceGrp,
       "serviceTable": serviceTable,
       "linkGrp": linkGrp,
       "linkServiceUsageTable": linkServiceUsageTable,
       "linkServiceUsageEntry": linkServiceUsageEntry,
       "linkServiceUsageUpVolume": linkServiceUsageUpVolume,
       "linkServiceUsageDownVolume": linkServiceUsageDownVolume,
       "linkServiceUsageNumSessions": linkServiceUsageNumSessions,
       "linkServiceUsageDuration": linkServiceUsageDuration,
       "linkServiceUsageConcurrentSessions": linkServiceUsageConcurrentSessions,
       "linkServiceUsageActiveSubscribers": linkServiceUsageActiveSubscribers,
       "linkServiceUpDroppedPackets": linkServiceUpDroppedPackets,
       "linkServiceDownDroppedPackets": linkServiceDownDroppedPackets,
       "linkServiceUpDroppedBytes": linkServiceUpDroppedBytes,
       "linkServiceDownDroppedBytes": linkServiceDownDroppedBytes,
       "packageGrp": packageGrp,
       "packageCounterTable": packageCounterTable,
       "packageCounterEntry": packageCounterEntry,
       "packageCounterIndex": packageCounterIndex,
       "packageCounterStatus": packageCounterStatus,
       "packageCounterName": packageCounterName,
       "packageCounterActiveSubscribers": packageCounterActiveSubscribers,
       "packageServiceUsageTable": packageServiceUsageTable,
       "packageServiceUsageEntry": packageServiceUsageEntry,
       "packageServiceUsageUpVolume": packageServiceUsageUpVolume,
       "packageServiceUsageDownVolume": packageServiceUsageDownVolume,
       "packageServiceUsageNumSessions": packageServiceUsageNumSessions,
       "packageServiceUsageDuration": packageServiceUsageDuration,
       "packageServiceUsageConcurrentSessions": packageServiceUsageConcurrentSessions,
       "packageServiceUsageActiveSubscribers": packageServiceUsageActiveSubscribers,
       "packageServiceUpDroppedPackets": packageServiceUpDroppedPackets,
       "packageServiceDownDroppedPackets": packageServiceDownDroppedPackets,
       "packageServiceUpDroppedBytes": packageServiceUpDroppedBytes,
       "packageServiceDownDroppedBytes": packageServiceDownDroppedBytes,
       "subscriberGrp": subscriberGrp,
       "subscribersTable": subscribersTable,
       "subscribersEntry": subscribersEntry,
       "subscriberPackageIndex": subscriberPackageIndex,
       "subscriberServiceUsageTable": subscriberServiceUsageTable,
       "subscriberServiceUsageEntry": subscriberServiceUsageEntry,
       "subscriberServiceUsageUpVolume": subscriberServiceUsageUpVolume,
       "subscriberServiceUsageDownVolume": subscriberServiceUsageDownVolume,
       "subscriberServiceUsageNumSessions": subscriberServiceUsageNumSessions,
       "subscriberServiceUsageDuration": subscriberServiceUsageDuration,
       "serviceCounterGrp": serviceCounterGrp,
       "globalScopeServiceCounterTable": globalScopeServiceCounterTable,
       "globalScopeServiceCounterEntry": globalScopeServiceCounterEntry,
       "globalScopeServiceCounterIndex": globalScopeServiceCounterIndex,
       "globalScopeServiceCounterStatus": globalScopeServiceCounterStatus,
       "globalScopeServiceCounterName": globalScopeServiceCounterName,
       "subscriberScopeServiceCounterTable": subscriberScopeServiceCounterTable,
       "subscriberScopeServiceCounterEntry": subscriberScopeServiceCounterEntry,
       "subscriberScopeServiceCounterIndex": subscriberScopeServiceCounterIndex,
       "subscriberScopeServiceCounterStatus": subscriberScopeServiceCounterStatus,
       "subscriberScopeServiceCounterName": subscriberScopeServiceCounterName}
)
