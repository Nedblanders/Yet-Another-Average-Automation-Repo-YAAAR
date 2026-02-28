# SNMP MIB module (CISCO-CDSTV-INGEST-TUNING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-INGEST-TUNING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:36 2026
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

ciscoCdstvIngestTuningMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750)
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIB.setRevisions(
        ("2010-06-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIB.setLastUpdated("201006240000Z")
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIB.setDescription("This MIB module defines ingest tuning configuration objects that facilitate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: CCP Cache Control Protocol CDS Content Delivery System CORBA Common Object Request Broker Architecture ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface FTP File Transfer Protocol MPEG Motion Picture Experts Group MSA Managed Services Architecture RTSP Real-Time Streaming Protocol SOAP Simple Object Access Protocol STB Set-Top Box VOD Video On-Demand Common terms: Catcher: Device responsible for receiving content (typically via satellite dishes and antennae) from content providers or from a Headend-In-The-Sky. Content Ingest: Acquisition of content from a source such as a catcher or an FTP server for storing it locally and making it available to streamers as needed. Device Roles: Vault: Content delivery application responsible for ingesting and storing video content and making it available to streamers and/or caching nodes. Caching Nodes: Content delivery application responsible for caching content from vault (using CCP) and then streaming content out to streamers over HTTP or CCP. Streamer: Content delivery application responsible for streaming video out to STB's. ISV: Content delivery application capable of acting as both a vault and as a streamer in a single device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvIngestTuningMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestTuningMIBNotifs = _CiscoCdstvIngestTuningMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 0)
)
_CiscoCdstvIngestTuningMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestTuningMIBObjects = _CiscoCdstvIngestTuningMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1)
)
_CdstvTrickModeSpeedTable_Object = MibTable
cdstvTrickModeSpeedTable = _CdstvTrickModeSpeedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 1)
)
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedTable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedTable.setDescription("A table of the trick-mode speed settings for ingest.")
_CdstvTrickModeSpeedEntry_Object = MibTableRow
cdstvTrickModeSpeedEntry = _CdstvTrickModeSpeedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 1, 1)
)
cdstvTrickModeSpeedEntry.setIndexNames(
    (0, "CISCO-CDSTV-INGEST-TUNING-MIB", "cdstvTrickModeSpeedIndex"),
)
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedEntry.setDescription("An entry (conceptual row) in the ingest trick-mode speed settings table. Rows are added for each configured trick-mode speed setting and deleted if a previously configured trick-mode is disabled. Note that trick modes need not be in ascending or descending order, and gaps are allowed, e.g. 2, -8, 16, -4 is a valid sequence of trick-mode entries.")
_CdstvTrickModeSpeedIndex_Type = Unsigned32
_CdstvTrickModeSpeedIndex_Object = MibTableColumn
cdstvTrickModeSpeedIndex = _CdstvTrickModeSpeedIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 1, 1, 1),
    _CdstvTrickModeSpeedIndex_Type()
)
cdstvTrickModeSpeedIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeedIndex.setDescription("An index into the table containing the ingest trick-mode speed settings.")


class _CdstvTrickModeSpeed_Type(Integer32):
    """Custom type cdstvTrickModeSpeed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-127, 127),
    )


_CdstvTrickModeSpeed_Type.__name__ = "Integer32"
_CdstvTrickModeSpeed_Object = MibTableColumn
cdstvTrickModeSpeed = _CdstvTrickModeSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 1, 1, 2),
    _CdstvTrickModeSpeed_Type()
)
cdstvTrickModeSpeed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cdstvTrickModeSpeed.setDescription("This object specifies a trick-mode speed for ingested content.")
_CdstvServerIngestMPEGSettings_ObjectIdentity = ObjectIdentity
cdstvServerIngestMPEGSettings = _CdstvServerIngestMPEGSettings_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 2)
)


class _CdstvServerPIDStandardization_Type(Integer32):
    """Custom type cdstvServerPIDStandardization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CdstvServerPIDStandardization_Type.__name__ = "Integer32"
_CdstvServerPIDStandardization_Object = MibScalar
cdstvServerPIDStandardization = _CdstvServerPIDStandardization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 2, 1),
    _CdstvServerPIDStandardization_Type()
)
cdstvServerPIDStandardization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerPIDStandardization.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerPIDStandardization.setDescription("This object specifies whether the MPEG-2 video assets have their program identifiers (PIDs) standardized at ingest so that most assets use the same PIDs. enabled(1) - PIDs for video assets are standardized at ingest disabled(2) - PIDs for video assets are not standardized at ingest")


class _CdstvServerSequenceEndRemove_Type(Integer32):
    """Custom type cdstvServerSequenceEndRemove based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CdstvServerSequenceEndRemove_Type.__name__ = "Integer32"
_CdstvServerSequenceEndRemove_Object = MibScalar
cdstvServerSequenceEndRemove = _CdstvServerSequenceEndRemove_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 2, 2),
    _CdstvServerSequenceEndRemove_Type()
)
cdstvServerSequenceEndRemove.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerSequenceEndRemove.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerSequenceEndRemove.setDescription("This object specifies whether a SEQ END header that is present at the end of the asset (and only at the end) is removed on ingest. enabled(1) - SEQ END header is removed on ingest disabled(2) - SEQ END header is not removed on ingest")


class _CdstvServerRateStandardize_Type(Integer32):
    """Custom type cdstvServerRateStandardize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CdstvServerRateStandardize_Type.__name__ = "Integer32"
_CdstvServerRateStandardize_Object = MibScalar
cdstvServerRateStandardize = _CdstvServerRateStandardize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 1, 2, 3),
    _CdstvServerRateStandardize_Type()
)
cdstvServerRateStandardize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServerRateStandardize.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServerRateStandardize.setDescription("This object specifies whether the MPEG-2 video assets have their rates standardized at ingest so that most assets use one of two standard rates, 3.75 Mbps for Standard Definition (SD) assets or 15 Mbps for High Definition (HD) assets. enabled(1) - Video asset rates are standardized at ingest disabled(2) - Video asset rates are not standardized at ingest")
_CiscoCdstvIngestTuningMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestTuningMIBConform = _CiscoCdstvIngestTuningMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 2)
)
_CiscoCdstvIngestTuningMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestTuningMIBCompliances = _CiscoCdstvIngestTuningMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 2, 1)
)
_CiscoCdstvIngestTuningMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvIngestTuningMIBGroups = _CiscoCdstvIngestTuningMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 2, 2)
)

# Managed Objects groups

ciscoCdstvIngestTuningMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 2, 2, 1)
)
ciscoCdstvIngestTuningMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-INGEST-TUNING-MIB", "cdstvTrickModeSpeed"),
        ("CISCO-CDSTV-INGEST-TUNING-MIB", "cdstvServerPIDStandardization"),
        ("CISCO-CDSTV-INGEST-TUNING-MIB", "cdstvServerSequenceEndRemove"),
        ("CISCO-CDSTV-INGEST-TUNING-MIB", "cdstvServerRateStandardize"))
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIBMainObjectGroup.setDescription("A collection of objects that provide status of ingest tuning configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdstvIngestTuningMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 750, 2, 1, 1)
)
ciscoCdstvIngestTuningMIBCompliance.setObjects(
    ("CISCO-CDSTV-INGEST-TUNING-MIB", "ciscoCdstvIngestTuningMIBMainObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvIngestTuningMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Ingest Tuning MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-INGEST-TUNING-MIB",
    **{"ciscoCdstvIngestTuningMIB": ciscoCdstvIngestTuningMIB,
       "ciscoCdstvIngestTuningMIBNotifs": ciscoCdstvIngestTuningMIBNotifs,
       "ciscoCdstvIngestTuningMIBObjects": ciscoCdstvIngestTuningMIBObjects,
       "cdstvTrickModeSpeedTable": cdstvTrickModeSpeedTable,
       "cdstvTrickModeSpeedEntry": cdstvTrickModeSpeedEntry,
       "cdstvTrickModeSpeedIndex": cdstvTrickModeSpeedIndex,
       "cdstvTrickModeSpeed": cdstvTrickModeSpeed,
       "cdstvServerIngestMPEGSettings": cdstvServerIngestMPEGSettings,
       "cdstvServerPIDStandardization": cdstvServerPIDStandardization,
       "cdstvServerSequenceEndRemove": cdstvServerSequenceEndRemove,
       "cdstvServerRateStandardize": cdstvServerRateStandardize,
       "ciscoCdstvIngestTuningMIBConform": ciscoCdstvIngestTuningMIBConform,
       "ciscoCdstvIngestTuningMIBCompliances": ciscoCdstvIngestTuningMIBCompliances,
       "ciscoCdstvIngestTuningMIBCompliance": ciscoCdstvIngestTuningMIBCompliance,
       "ciscoCdstvIngestTuningMIBGroups": ciscoCdstvIngestTuningMIBGroups,
       "ciscoCdstvIngestTuningMIBMainObjectGroup": ciscoCdstvIngestTuningMIBMainObjectGroup}
)
